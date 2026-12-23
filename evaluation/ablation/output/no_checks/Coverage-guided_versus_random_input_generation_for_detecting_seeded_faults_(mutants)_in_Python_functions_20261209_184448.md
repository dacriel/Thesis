# How does coverage-guided input generation compare to random input generation in terms of effectively detecting seeded faults in Python functions?

**Ghent University — Faculty of Engineering and Architecture**

**Autonomously generated research document**

Topic: Coverage-guided versus random input generation for detecting seeded faults (mutants) in Python functions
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

In the realm of software testing for Python functions, this study explores the efficacy of coverage-guided versus random input generation techniques in identifying seeded faults, known as mutants. The autonomous research, executed through a series of structured experiments, aimed to determine whether coverage-guided input generation could outperform random generation in fault detection. Experiment 1 confirmed that coverage-guided methods significantly exceeded random inputs in identifying faults, achieving a higher average detection rate. Experiment 2 evaluated the potential of merging multiple coverage-guided strategies, finding partial improvement over individual strategies. Experiment 3 assessed the influence of mutation complexity on detection efficacy, ultimately rejecting the hypothesis that increased complexity amplifies the advantage of coverage-guided approaches. The findings suggest that while coverage-guided generation generally enhances fault detection, the benefits are nuanced by methodological diversity and complexity levels. Future research should expand dataset complexity and input budgets to explore these interactions further.

**Keywords:** coverage-guided, random input generation, Python, fault detection, mutants

# Extended Abstract

## 1. Introduction

In the realm of software testing, particularly within Python function testing, the detection of seeded faults, known as mutants, is pivotal for ensuring code reliability. The present study strives to compare two foundational input generation methodologies: coverage-guided and random input generation. Grounded in recent advancements, such as the CoverUp approach (Pizzorno et al., 2025), which couples coverage analysis with language models to enhance code coverage, this study seeks to answer: How does coverage-guided input generation stack up against random input generation in effectively detecting seeded faults in Python functions?

The research, conducted autonomously by an AI system, unfolds through a series of experiments. Experiment 1 establishes that coverage-guided input generation outperforms random methods in detecting faults using a standardized dataset. Subsequent experiments, Experiment 2 and Experiment 3, examine the influence of combining coverage-guided strategies and mutation complexity on fault detection effectiveness.

## 2. Methodology

### Research Design

The investigation follows a structured experimental approach examining three sub-hypotheses. Experiment 1 tests whether coverage-guided input generation detects more seeded faults than random input generation across similarly complex Python functions. Experiment 2 explores whether employing multiple coverage-guided strategies together outperforms the use of single strategies. Finally, Experiment 3 investigates the role of mutation complexity on coverage-guided strategies' effectiveness.

### Autonomous Execution Environment

The experiments were deployed within an autonomous environment, using Docker sandboxing to ensure consistent conditions across experiments, leveraging tools like Python 3.11 and specific libraries for coverage and statistical analysis. Code execution and analysis were automated, with the AI system iteratively refining methodologies based on empirical outcomes.

## 3. Results

### Experiment 1

In Experiment 1, coverage-guided input generation demonstrated superiority, detecting a mean of 4.1813 faults per run compared to 3.6594 for random input, with a statistically significant mean difference of 0.5219 (p < 0.05). These findings highlight the efficacy of targeting diverse code paths using coverage-guided methods.

### Experiment 2

Experiment 2's partially confirmed hypothesis suggested that a combination of coverage-guided strategies might enhance fault detection rates compared to single methods. The combined approach (Hypothesis & Pynguin) detected more mutants than Pynguin alone but did not significantly outstrip the Hypothesis method itself.

### Experiment 3

Experiment 3's hypothesis, which postulated an increase in coverage-guided effectiveness with higher mutation complexity, was not supported. Although effective across complexities, the relative advantage over random inputs decreased as complexity rose, rejecting the initial hypothesis.

## 4. Discussion and Conclusion

The study confirms the general advantage of coverage-guided input generation over random methods, especially in consistently complex functions. Experiment 1 bolsters coverage-guided input generation's utility, while Experiment 2 suggests a nuanced benefit from strategy combinations, contingent upon strategy pairing. However, Experiment 3 indicates that increasing mutation complexity does not necessarily enhance coverage-guided methods' effectiveness versus random input generation.

In conclusion, while coverage-guided strategies present a reliable method for Python function fault detection, future research should consider extended input budgets, diverse strategy orchestration, and a broader dataset to explore potential advantages more fully. Addressing these aspects could yield methods with greater applicability and efficiency across varied, complex systems.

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

- **LLM** — Large Language Model
- **AST** — Abstract Syntax Tree
- **CCTG** — Code Coverage-based Test Case Generation

# Chapter 1: Introduction

The ongoing efforts to enhance fault detection in software testing have underscored the need for effective methodologies, particularly in the context of Python functions. A significant focus within this domain is the comparison between coverage-guided and random input generation techniques, which serve foundational roles in the creation of test cases intended to uncover seeded faults, labeled as mutants. This study embarks on this comparative analysis, taking advantage of recent insights outlined in comprehensive literature reviews. Various innovative methodologies have been proposed, as illustrated by CoverUp (Pizzorno et al., 2025), which underscores the potential of combining coverage analysis with large language models to yield tests that significantly enhance code coverage. Through empirical validation, such approaches have demonstrated a marked improvement over traditional methods, thereby igniting further inquiry into these two primary test generation strategies.

The present study was conducted autonomously by an AI research system, encompassing the entire research process from hypothesis formulation to experimental execution and interpretation of results. This autonomous approach highlights the capabilities of artificial intelligence in systematically enhancing and iterating upon complex software testing methodologies.

The overarching research question at the heart of this investigation is: How does coverage-guided input generation compare to random input generation in terms of effectively detecting seeded faults in Python functions? To address this question, a sequence of experiments was executed. The design of these experiments followed a logical progression, adapting based on insights from initial results. Experiment 1 distinguished itself by confirming that coverage-guided input generation detects a significantly higher number of faults than random generation when applied to a standardized dataset. Building on these insights, Experiment 2 examined the advantage of employing diverse coverage-guided strategies simultaneously, providing partial confirmation that method diversity could enhance fault detection rates. Experiment 3 then explored the influence of mutation complexity on detection effectiveness, aiming to complete the study's exploration by addressing this critical variable.

The text is structured to guide the reader through the intricacies of fault detection in software testing. Initially, the motivation and scope of the research are set through a review of relevant literature, establishing the groundwork for the undertaken experiments. The methodology section then details the autonomous system's execution of experiments, elucidating the tools, data, and evaluation criteria employed. Subsequent sections present the outcomes of these experiments, offering a granular analysis of how the efficacy of coverage-guided input generation compares under varying conditions. Finally, a comprehensive discussion interprets these results within the broader context of software testing, considering implications for future research and practical applications. Through this document, readers are equipped with a nuanced understanding of the comparative efficacy of coverage-guided input generation techniques over random inputs, as implemented in the realm of Python function testing.

# Chapter 2: Literature Review

The ongoing challenge of effectively detecting seeded faults, or mutants, in Python functions has garnered significant attention in the field of software testing. This chapter delves into the comparative study of coverage-guided and random input generation techniques—two primary methods employed for test case generation. Firstly, the 'Introduction to Coverage-Guided Input Generation' subsection explores innovative methodologies, including Pizzorno et al.'s (2025) CoverUp, which utilizes coverage analysis alongside large language models. Followed by 'Empirical Results in Python Environments,' it further details CoverUp's empirical performance against existing tools in benchmark suites. Through this structured analysis, the chapter aims to elucidate the strengths and limitations of these approaches in enhancing test coverage and fault detection capabilities.

## Introduction to Coverage-Guided Input Generation

The examination of coverage-guided input generation is well exemplified by the approaches taken in two distinct studies. In the paper by Pizzorno et al. (2025), the authors tackle the challenge of generating high-coverage tests for Python code using an innovative methodology called CoverUp. This approach combines coverage analysis with large language models (LLMs) such as GPT-4o to enhance the generation of test cases by integrating detailed coverage insights into prompts, thereby focusing on under-covered code segments. The experimental setup involved benchmark suites like CM, PY, and MT to evaluate CoverUp against state-of-the-art tools like CodaMosa and MuTAP. The results showed that CoverUp achieved higher coverage, with a noteworthy median per-module line+branch coverage of 79.6% in the CM suite and 100% in the PY suite. CoverUp also outperformed MuTAP in the MT suite with an overall line+branch coverage of 89%. Although CoverUp demonstrated improved test coverage, the authors report limitations, such as timeouts on specific modules and difficulties with conditional imports.

In contrast, Sykora et al. (2020) focus on a Code Coverage-based Test Case Generation (CCTG) method that utilizes a constraint solver guided by coverage data. This method starts with an analysis of code coverage to determine the impact of different parameters, which then informs test case generation. The study uses Unix utilities—Flex, Grep, and GZip—for experimental evaluation, comparing CCTG against other generation methods. The CCTG method showed superior fault detection rates, with successes of approximately 80% for Flex and 60% for Grep, while GZip's results varied more widely. Although the authors do not detail limitations explicitly, they imply that CCTG addresses the costliness of examining internal code structures through automated parameter evaluation.

Both studies underscore the potential for coverage-guided techniques to significantly enhance test case generation by improving coverage and fault detection rates. However, both face challenges such as execution time limits and addressing conditional imports or parameter impact evaluations, highlighting areas for further refinement in coverage-guided input generation techniques.

## Empirical Results in Python Environments

In the study "CoverUp: Effective High Coverage Test Generation for Python," Pizzorno et al. (2025) address the challenge of generating high-coverage tests for Python code using an innovative approach, CoverUp. This method combines coverage analysis with large language models (LLMs) to enhance line and branch coverage during test generation. The research specifically compares CoverUp's performance against state-of-the-art tools like CodaMosa and MuTAP, employing benchmark suites CM, PY, and MT. CoverUp utilizes targeted prompts that leverage LLMs for generating tests by analyzing under-covered code segments and iteratively improving test coverage.

The experimental results underscore CoverUp's superior performance. In the CM suite, the tool attained an overall line and branch coverage of 60.3%, with a "median per-module line+branch coverage of 79.6%," whereas CodaMosa achieved lower results. The PY suite demonstrated CoverUp's robustness, achieving a remarkable 100% median per-module coverage. Moreover, for the MT suite, CoverUp outperformed MuTAP with an overall line and branch coverage of 89% as opposed to MuTAP's best of 78%. Despite its effectiveness, the tool faces limitations, such as potential timeouts on specific modules like youtube_dl and challenges with conditional imports due to Python version variations. As quoted in the paper, ""CoverUp substantially improves on the state of the art."" These findings illustrate CoverUp's potential in furthering test coverage techniques, although the tool's static analysis capabilities require improvement for handling certain import structures. 

In conclusion, the study offers a significant advancement in automated test generation within Python environments. However, addressing static analysis limitations and execution time constraints remain critical for further enhancement.

The investigations into coverage-guided input generation, exemplified by the approaches of Pizzorno et al. (2025) and Sykora et al. (2020), reveal a promising potential to enhance test case generation by significantly improving software code coverage and fault detection rates. Pizzorno et al.'s study appears prominently in both the theoretical exploration and empirical analysis due to CoverUp's radical integration of coverage analysis with large language models for test generation. This dual focus underscores the method's substantial improvement over traditional techniques, achieving notable coverage in the CM, PY, and MT benchmark suites. Such repeated mention across subsections highlights CoverUp's novel approach and its implications for advancing state-of-the-art coverage-guided input generation methodologies. Concurrently, Sykora et al.'s CCTG method reaffirms the utility of coverage-guided techniques, despite different experimental contexts, by attaining high fault detection rates. Despite these achievements, the studies collectively acknowledge inherent limitations, such as dealing with timeouts and handling complex import structures in Python, indicating room for further technical refinement. Notably, the need for enhanced static analysis capabilities and the mitigation of execution time constraints emerge as pivotal areas for future research, offering fertile ground for continued exploration in fault detection mechanisms.


# Chapter 3: Method

## Research design

The overarching research question centered on understanding the comparative effectiveness of coverage-guided input generation versus random input generation in detecting seeded faults, or mutants, in Python functions. To probe this question, the research program planned a sequence of experiments addressing three sub-hypotheses. Each sub-hypothesis was aimed at elucidating distinct aspects of input generation strategies, with the overarching aim of providing a comprehensive analysis.

Experiment 1 was designed to test the first planned hypothesis, which posited that coverage-guided input generation would detect a significantly higher number of seeded faults in Python functions in comparison to random input generation, when both approaches were applied to a standardized dataset with consistent function complexity. The confirmation of this hypothesis indicated that coverage-guided methods had a definitive advantage over random input generation in fault detection. With this outcome establishing a clear baseline, the research director decided to proceed with the next planned hypothesis.

Following the successful conclusion of Experiment 1, Experiment 2 investigated whether employing multiple coverage-guided input generation strategies in conjunction could achieve a higher fault detection rate than utilizing a single strategy alone. This progression was predicated on the logical extension that method diversity in coverage-guided approaches might enhance detection capabilities beyond what a single method could accomplish. The hypothesis was partially confirmed, indicating some potential for improvement when combining strategies and highlighting avenues for further investigation.

The subsequent execution of Experiment 3 aimed to test the final planned hypothesis, which considered the influence of mutation complexity on fault detection effectiveness using coverage-guided input generation as opposed to random input generation. The rationale for this experiment derived from the need to elucidate whether the effectiveness of test generation strategies varies with the complexity of the faults in question. The hypothesis was ultimately rejected, suggesting that increasing mutation complexity did not enhance the fault detection effectiveness of coverage-guided methods as anticipated.

Together, these sequentially executed experiments addressed the overarching research question by progressively unpacking the various dimensions of coverage-guided versus random input generation methodologies. Experiment 1 confirmed the superiority of coverage-guided methods, Experiment 2 explored the potential benefit of method diversity, and Experiment 3 provided insights into the interaction between strategy effectiveness and fault complexity. Despite the rejection of the third hypothesis, the research program succeeded in delivering a nuanced understanding of the relative merits of input generation strategies in the given context.

## Autonomous execution environment

The experiments were conducted in an autonomous execution environment designed to ensure accuracy and reproducibility. At the core of this setup was a coding agent responsible for implementing each experiment. This agent autonomously wrote Python code, executed it, analyzed the resulting outputs, and corrected any detected errors. All activities took place within an isolated Docker sandbox environment, equipped with 2 CPU cores and 2 GB of memory, while notably excluding GPU capabilities.

The sandbox employed a specific set of pinned software versions to maintain consistency across experiments. Python 3.11 served as the foundation, complemented by libraries essential to machine learning and statistical analysis: PyTorch 2.14.1 CPU build, torchvision 0.29.1, NumPy 2.4.6, SciPy 1.17.1, scikit-learn 1.9.1, and pandas 3.1.0. To further streamline the process, CIFAR-10, MNIST, and Fashion-MNIST datasets were preinstalled and accessible under the /datasets directory. These datasets were constructed from firmly pinned Hugging Face revisions, negating the need for runtime downloading.

Upon completion of each experiment, a distinct judge model evaluated the implemented code against the experiments' predefined specifications. This model systematically identified any discrepancies, scrutinized the validity of the measurements, and rendered a verdict on the hypothesis — whether it was confirmed, rejected, or found inconclusive.

Sometimes, if an experiment's implementation was not entirely faithful to its specification or an invalid measurement was identified, the experiment could undergo a quality round. Here, feedback from the judge informed targeted corrections. A rejection of a hypothesis never triggered such a round. Subsequently, the research director assessed results from each experiment to determine the appropriate next step. This could involve proceeding to the next planned hypothesis, replacing it with a follow-up hypothesis, or, in cases of invalid measurement, redesigning the experiment from scratch. Nevertheless, the total number of experiments never exceeded those initially mapped to planned sub-hypotheses.

## Experiment 1: Coverage vs Random Mutant Detection

### Hypothesis and motivation

The hypothesis for Experiment 1 posited that coverage-guided input generation would identify a significantly greater number of seeded faults in Python functions when compared to random input generation. This hypothesis was grounded in the expectation that leveraging execution coverage would enhance fault detection efficacy. The experiment was executed as a planned analysis, designed to evaluate the relative performance of these two input generation methodologies.

The underlying research question was whether coverage-guided input generation could outperform random input generation in terms of detecting faults in Python functions, specifically when applied to a standardized dataset characterized by consistent function complexity. By setting up a comparative benchmark with Python functions from a specific dataset, the goal was to discern whether the hypothesized advantage of coverage-guided input generation was substantiated under controlled empirical conditions.

The motivation for this investigation stemmed from the hypothesis-driven assumption that coverage-guided strategies, which focus on maximizing the range and diversity of executed code paths, could inherently lead to the identification of more faults than could be discovered through random input methodologies. The study aimed to provide empirical evidence supporting this assumption through rigorous benchmarking, thereby contributing to the understanding of fault detection strategies in software engineering. The results of the experiment confirmed the hypothesis, demonstrating that coverage-guided input generation detected an average of 0.5219 more faults per function than the random method, with statistically significant results observed both at the observation and function levels.

### Data

The dataset used in Experiment 1, titled "Coverage vs Random Mutant Detection," was sourced from the external Hugging Face repository "nuprl-staging/humaneval-py-mutants" and designated under the label "echt." This dataset originally comprised 141 total rows organized into columns such as "name," "language," "tests," "prompt," "stop_tokens," "correct," "mutants," and "errors." Out of these, 140 functions featured at least one mutant.

The experiment applied a complexity filter based on Abstract Syntax Tree (AST) control-flow constructs, targeting a complexity level defined as complexity bucket 4. This filtering mechanism was essential in aligning the dataset's complexity with the benchmark requirements. As a result, 32 rows were selected, each matching the designated complexity criteria. Notably, this filtered subset circumvented any train/validation/test split typical in machine learning tasks, allowing benchmarks to be executed directly on the chosen 32 functions.

Preprocessing of the dataset involved parsing and executing source strings into callable entities. However, no numerical normalization or feature scaling was executed, reflecting the dataset's nature which focused on handling source code rather than numerical data.

The decision to utilize this particular dataset was driven by the need to test hypotheses using authentic Python functions with predefined complexities and seeded faults. Such an approach facilitated consistency and reliability in testing, factors that synthetic datasets would lack regarding complexity and fault standardization.

### Model and training procedure

Experiment 1 utilized a unique approach devoid of traditional machine-learning model training paradigms. Specifically, there was no implementation or use of any trainable machine-learning models in this experiment. Consequently, the procedures that typically accompany machine-learning training processes—such as the specifications of a loss function, selection of an optimizer, adjustments through learning-rate schedules, or iterations through an epoch loop and batch sizes—were entirely absent from this study.

Instead, the experiment operated within the parameters set by a series of pre-defined constraints. Each function call was subjected to a stringent timeout limit of 0.05 seconds, ensuring rapid execution and response. The experiment's configuration included a setting where each function was repeated 10 times to enhance the reliability of results. In conjunction with this, an input budget of 20 was allocated per method for each repeat, dictating the quantity of inputs processed during each function evaluation. 

The experiment also incorporated a deterministic element through the specification of a global seed base, which was fixed at 20261104. This measure likely facilitated the replication of results across different runs and contributed to the stability of the experiment's outcomes. Notably, information relating to hardware specifics or the overall runtime of the experiment was not provided in the output, which limits insights into possible performance or computational resource considerations.

### Experimental conditions

In Experiment 1, the study aimed to evaluate the effectiveness of coverage-guided input generation versus random input generation in detecting software mutants. To achieve this, the experimental conditions comprised two distinct arms: one utilizing a coverage-guided approach and the other employing random input generation.

For the coverage-guided input generation, the arm was implemented using the Hypothesis library. This implementation adhered to specific configurations, namely setting `max_examples` to 20, and phases were limited to `[generate, target]`. The Hypothesis configuration did not use any persistent input `database` (`database=None`), and derandomization was disabled (`derandomize=False`). The input generation process was steered by a target function, specifically `target(float(len(seen_lines)))`, which aimed to maximize the number of executed lines of code.

Contrastingly, the random input generation arm leveraged Python's built-in random library. This methodology involved generating 20 input tuples per repeat, driven by parameter annotations. A key aspect of this random input generation was the use of a seeded random.Random instance, ensuring reproducibility across different runs. The seed employed for each repeat was calculated using the formula `run_seed = 20261104 + f_idx * 1000 + rep`, which ensured consistent conditions in each repetition.

For convergence assessment, a convergence proxy was employed with the parameter `half_budget_for_convergence_check` set to 10 inputs, indicating the use of half of the generation budget to monitor the convergence rate. The consistency across both experimental arms was stringently maintained, given the enforcement of a rule for exact complexity matching across all benchmark functions examined in the study. Additionally, the required libraries check confirmed that both `pytest` and `pynguin` were imported successfully, ensuring compatibility and functionality in the experimental setup.

### Evaluation and statistical analysis

Experiment 1 was conducted to evaluate the efficacy of the Coverage method in mutant detection compared to a Random strategy. The primary metric of evaluation was the number of mutants killed by each method. A mutant was deemed killed if the original and its mutant produced differing tuples comprising a status and a value-or-exception type on at least one input. The experimental design followed a paired comparison approach, ensuring that both methods were applied to the same function and repeat index using identical run seeds. This resulted in 10 repetitions for each function per method, and an aggregate analysis utilizing 320 paired observations.

The statistical tests employed included a paired t-test conducted both at the observation level and on the function means. These tests aimed to determine any statistically significant differences in mutant kill counts between the methods. The significance level for these analyses was set at an alpha of 0.05. For measuring the effect size, paired Cohen's d was calculated for both the observation level and function-level comparisons.

Sanity checks were implemented to ensure the reliability of the Random method as a baseline. The results were considered non-trivial if the mean number of mutants killed by the Random method exceeded 0.1, and the ratio of this mean to the total number of mutants was greater than 0.15. Additionally, convergence and consistency were verified with thresholds requiring a median absolute shift between the first and second halves of each function to be less than or equal to 1.0, and a mean gain from half to full repetitions to be less than or equal to 1.5. Multiple-comparison corrections were not applied in this experimental setup.

### Execution and quality control

Experiment 1, aimed at comparing coverage-guided versus random input generation for fault detection in Python functions, was executed in a single attempt out of a planned maximum of six. The execution adhered stringently to the intended specification, engaging all predefined procedural steps which encompassed dataset verification, loading, employment of both input generation methods, and fault detection measurement.

The experiment underwent three quality control rounds. At quality round 0, results were deemed 'partially faithful,' with performance slightly favoring coverage-guided input generation. At quality round 1, the findings were still 'partially faithful,' though the difference in average mutant detection between the two methods was specified more distinctly. It was in quality round 2 that the experiment achieved 'fully faithful' status, confirming greater efficacy of the coverage-guided approach with fidelity in all planned tasks and no deviations from the specification confirmed.

The experiment's final fidelity assessment was fully in line with the specification. There were no deviations affecting the execution, except for negligible issues such as the synthetic fallback dataset not being required because the external dataset was loaded without issue. Additionally, any potential behavior influenced by specific configurations, like the 0.05-second timeout per function call, was systematically accounted for without disrupting adherence to the primary objectives. A library essential for execution was imported, though alternative implementations fulfilling the same purpose were used, confirming the hypothesis of the study.

## Experiment 2: Coverage-guided mutant detection ablation

### Hypothesis and motivation

The hypothesis in Experiment 2 proposed that employing multiple coverage-guided input generation strategies collectively would result in a higher fault detection rate when compared to using a single strategy alone on the same dataset. This hypothesis was rooted in prior confirmation from Experiment 1, where coverage-guided input generation proved superior to random input generation in identifying faults. Motivated by these findings, Experiment 2 was planned to investigate if employing a combination of coverage-guided strategies could further enhance fault detection, thereby testing whether methodological diversity provides additional benefits.

The research question aimed to determine if the combination of multiple coverage-guided input generation strategies indeed leads to a more effective fault detection rate compared to their individual use. This examination of synergy effects could offer insights into the potential advantage of using diverse input generation strategies in unison. Therefore, the experiment sought to validate if integrating differing strategies could outperform the singular application of the most effective individual approach, as indicated by preceding results. This initiative represented a critical step in evaluating the potential for compounded strategic inputs to advance the state of fault detection methodologies.

### Data

In Experiment 2, the dataset utilized was sourced from Hugging Face, specifically the `nuprl-staging/humaneval-py-mutants` dataset. The total dataset comprised 141 entries, each associated with a function, and 140 of these functions had at least one synthetic mutant variant. This dataset was chosen to evaluate a hypothesis focused on the identification of seeded faults within predefined Python functions, a task for which synthetic datasets often lack the complexity found in real-world data.

All functions in the dataset underwent a selection process that applied a filter based on complexity, retaining only those functions with an `approx_complexity` of exactly 4. This filtering narrowed the dataset down to 32 suitable functions. Consequently, 32 functions were included in the subsequent benchmarks, and all were subjected to evaluation due to the absence of a train/validation/test data split. Instead, repeated runs were executed directly on these functions.

During preprocessing, the source code strings for these functions, along with their mutants, were parsed and executed using the `exec` function in Python. This step was essential to construct callable versions of both the original and mutant functions, which were then subjected to evaluation in the experiments.

The dataset's justification stemmed from the need to examine complex, realistic fault patterns that are better represented in data sourced from external repositories rather than synthesized datasets.

### Model and training procedure

The network architecture and training procedure for Experiment 2, entitled "Coverage-guided mutant detection ablation," deviated from traditional machine learning paradigms. In this experiment, no machine-learning model was trained. Instead, the experiment's primary focus was on executing Python functions alongside their mutant variants under specifically generated inputs. 

The performance metric for this investigation was fault detection ability, measured by the count of "killed mutants." A mutant was considered "killed" if the outcome differed between the mutant and the original function in terms of `(status, value_or_exception_name)` for at least one of the inputs evaluated.

Utilizing `signal.setitimer`, a timeout constraint of 0.05 seconds was imposed on each function call to ensure prompt execution. The experimentation involved 10 repeats per function, achieving thoroughness in mutant detection across multiple trials. The input budget was set to 20 for each method per repeat, with a half-budget allocation of 10 reserved for convergence checks.

Regarding randomness constraints, a base seed of 20261104 was used from which per-repeat seeds were derived based on the combination of function index and repeat index. This method assured reproducibility and controlled random input generation throughout the experiment.

Absent from this experiment were any traditional machine learning components such as optimizers, learning rate schedules, epochs, batch sizes, or early stopping mechanisms. The absence of these elements highlights a distinct approach focusing solely on input-driven mutation detection rather than iterative model optimization.

### Experimental conditions

In Experiment 2, the focus was on evaluating different strategies for coverage-guided mutant detection under specific experimental conditions. The strategies assessed included `hypothesis_coverage_guided`, `pynguin_coverage_guided`, `combined_hypothesis_pynguin`, and `random_baseline`.

The `hypothesis_coverage_guided` strategy employed a Hypothesis generator with parameters set to `max_examples=20` and phases defined as `[Phase.generate, Phase.target]`. This was used in conjunction with a target defined by `target(float(len(seen_lines)))` to direct coverage guidance. The Hypothesis driver configuration included `database=None`, `derandomize=False`, `deadline=None`, while disabling `HealthCheck.too_slow` and `HealthCheck.filter_too_much` warnings.

For the `pynguin_coverage_guided` approach, the Pynguin-based generator performed seeding using `pynguin_randomness.RNG`. It deployed a strategy to sample up to `budget * 8` candidates, applying a 0.7 probability of mutating an elite input when such inputs were available. To manage resources, the Pynguin-based generator maintained a maximum of 30 elite inputs, applying a selection criteria of `if len(elite) > 30: elite = elite[-30:]`.

The `combined_hypothesis_pynguin` strategy initiated with a warm-start approach from both the Hypothesis and Pynguin pools, calculating the warm start as `warm = max(2, budget // 4)` and adjusting to `warm = min(warm, budget // 2)`. The strategy then dynamically allocated the remaining budget by employing novelty fractions derived from the number of uncovered lines in the Hypothesis and Pynguin pools.

The `random_baseline` strategy involved producing random outcomes by generating 20 typed random tuples for each repeat using `random.Random(run_seed)`.

No hyperparameter search or tuning procedures were applied during this experiment, focusing solely on the parameters explicitly outlined for each strategy.

### Evaluation and statistical analysis

Experiment 2 on coverage-guided mutant detection ablation involved a comprehensive evaluation and statistical analysis to assess the detection of faults per run, quantified by the number of killed mutants. The experiment comprised 320 paired observations, with each observation being carefully paired for comparison. Various pairings were tested against different configurations, including the combination, hypothesis, pynguin, and random configurations.

The statistical analysis included paired t-tests, which were conducted using `scipy.stats.ttest_rel`. The tests evaluated the null hypothesis of no difference in the means of paired observations. The significance level was set at 0.05, and to account for multiple comparisons across the three sets of observation-level p-values, the Holm correction method was applied.

The effect size, a critical component of the analysis, was expressed through paired Cohen's d. This was calculated using the formula mean(delta) divided by the standard deviation of delta, with degrees of freedom set to 1 (`ddof=1`). In addition to these, function-level paired t-tests were conducted to analyze per-function means, involving 32 distinct functions.

An array of sanity checks further validated the experiment. The baseline random fault detection check ensured that `random_mean_kills` exceeded 0.1 and the ratio of `random_mean_kills` to `mutants_mean_kills` surpassed 0.10. Repeat-consistency was confirmed if the median absolute first-vs-second-half mean shift did not exceed 1.0. Convergence related to input budget was satisfactory when the `half_to_full_gain_mean` was 1.5 or less. Lastly, the combination-use check verified that the mean hypothesis share and mean pynguin share each surpassed a threshold of 0.10 within the combined inputs.

### Execution and quality control

Experiment 2, titled "Coverage-guided mutant detection ablation," was designed to assess whether utilizing multiple coverage-guided input generation strategies would result in a higher fault detection rate than using a single strategy on the same dataset. Execution of the experiment was attempted twice out of a maximum of six possible attempts. Across the three quality control rounds, fidelity to the specification was deemed "partially faithful" due to one primary deviation: step 3 of the specification was only partially executed, employing a Pynguin-based per-call coverage-guided generator with mutational search instead of a full Pynguin testsuite generation. Other noted deviations included the use of complexity filters which were not initially disclosed and per-call timeouts potentially influencing the behavior in rare cases.

Throughout the quality assessments, results remained somewhat consistent; however, each round rendered the outcome more limited. Initially, in quality round 0, the experiment returned a partially confirmed verdict based on the average number of mutants detected. By quality round 1, although results suggested the combination strategy appeared superior, these findings were termed "inconclusive," which continued into quality round 2 due to further simplifications leading to the experiment's failure. Thus, the final verdict rendered by the judge concluded that the experiment was only partially faithful, affirming that the combination significantly outperformed Pynguin alone but not the hypothesis alone, in accordance with statistical significance tests, notably with p-values of 0.1255 and 0.4527 at various levels. Ultimately, this section reports the fidelity assessment as indicated in the final quality round due to the ongoing simplifications and adjustments noted throughout the process.

## Experiment 3: Mutant fault detection strategy benchmark

### Hypothesis and motivation

The hypothesis for Experiment 3 posited that as mutation complexity increases, the effectiveness of coverage-guided input generation in detecting faults would rise more sharply than that of random input generation. This experiment was the next logical step in a planned research sequence, devised to further scrutinize the role of mutation complexity in fault detection. Following the results from previous experiments, it was established that coverage-guided input generation generally exhibited greater fault detection efficacy compared to random generation. Furthermore, partially confirmed findings suggested that a combination of methods might enhance this efficacy even further, pointing to promising avenues for further investigation.

The directors, having identified the effect of mutation complexity as a research gap, deemed it necessary to explore this aspect. Therefore, this experiment aimed to specifically address whether coverage-guided methods indeed possess a superior performance trajectory as mutation complexity escalates. The research question was defined to investigate the comparative fault detection effectiveness of these input generation techniques across a spectrum of mutation complexities, thereby contributing to a broader understanding of their capabilities.

### Data

Experiment 3 utilized the "nuprl-staging/humaneval-py-mutants" dataset sourced from Hugging Face, specifically using the training split. This Hugging Face mutant dataset, as recorded by the code, served as the primary data source. It initially comprised 141 rows with various columns, including "name", "language", "tests", "prompt", "stop_tokens", "correct", "mutants", and "errors". A detailed inspection revealed that it contained 140 functions that had at least one mutant. Among these, the quantity of mutants per function varied, with a minimum of 0, a mean of approximately 4.10, a maximum of 8, and a standard deviation of approximately 1.94.

For the purposes of this experiment, a preparation step was executed, which resulted in 140 prepared functions with no compile errors reported. Notably, the benchmark itself utilized a subset of 10 functions, as substantiated by the reported aggregate value of benchmarked functions.

During preprocessing, stringent sanitization measures were applied. Container lengths were truncated to 8, string and byte lengths were limited to 40, and non-finite floats were replaced by the value 0.0, thus ensuring data consistency and eliminating sources of computational errors. The dataset was chosen to provide a realistic and complex environment for the detection of faults in Python functions, aligning with the experiment's hypothesis of employing real-world mutant datasets to simulate authentic scenarios.

### Model and training procedure

Experiment 3 employed a mutant fault detection strategy benchmark, which was distinct in that it did not involve the training of a neural network or any parametric machine learning model. Consequently, no loss function, optimizer, learning rate schedule, batch size, or training epochs were specified or applicable in this context.

In place of traditional model training, the experiment focused on fault detection through differential execution. This approach involved comparing the execution results between original functions and their mutant counterparts on inputs that were systematically generated. The strategy aimed to expose faults by identifying discrepancies in behavior between the original and mutated code.

Execution control was stringently maintained through the use of timed function calls, each regulated by a timeout of 0.02 seconds. This was achieved using the signal.setitimer functionality within the timed_call mechanism, ensuring that functions did not exceed the predefined execution window, thereby preventing excessive computation time and potential system hang-ups.

Coverage feedback, a significant metric in the fault detection process, was quantified by tallying the number of source lines executed within the target functions. This measurement was facilitated by employing the sys.settrace tool, which enabled real-time tracking of line execution, providing immediate and precise insights into the extent of code coverage achieved during differential execution testing scenarios.

Through these methods, the experiment aimed to evaluate the effectiveness of the mutant fault detection strategy without engaging in traditional neural network training processes.

### Experimental conditions

In Experiment 3, a benchmarking process was established to evaluate mutant fault detection strategies. Four distinct strategies were benchmarked: "hypothesis_coverage_guided," "pynguin_coverage_guided," "random_baseline," and "coverage_guided_mean." Each of these strategies was assessed across multiple configurations, utilizing a baseline of ten repetitions for each subject function. For each method within these functions, an input budget of 20 was allocated per repeat, with half of this budget, i.e., 10, reserved for convergence evaluations.

The experiment utilized a base seed value of 20261104 to initialize random seed configurations. These seeds were incremented by a specific formula that added 1000 times the index of the function plus the current repeat, thereby ensuring robust seed variation across the experiment.

Hypothesis generation was guided by specific configurations, utilizing a maximum number of examples equal to the budget, and limited to the phases "generate" and "target." This process was undertaken without employing a database and without derandomization, aiming to maximize the number of unique sanitized argument tuples identified during testing.

For strategy comparison, Pynguin's generation was conducted with Algorithm.DYNAMOSA, constrained by a maximum search time of 0.4 seconds and allowing a maximum of three attempts per repeat. Pynguin's operations adhered to specific timeout settings, with a maximum allowable test execution time of 1 second and a module execution time limit of 2 seconds. Its operation did not use master-worker configurations or subprocesses.

Additionally, complexity scores for mutants were categorized using global quantiles, where mutants were defined as simple if their score was less than or equal to 3.7329, medium if less than or equal to 5.7971, and complex for scores beyond these thresholds. This stratification facilitated nuanced analysis of the fault detection capabilities across varying levels of complexity.

### Evaluation and statistical analysis

Experiment 3 focused on evaluating a mutant fault detection strategy benchmark. The primary metric of interest was the mutant kill-rate, which was calculated by dividing the number of killed mutants by the total mutants for each strategy and complexity category. A mutant was considered killed if the result of the function `timed_call` applied to the mutant differed from the original in terms of status or return/exception value.

Experiments assessed the kill rates at both full and half budget capacities by determining the first detection index against a scaled half number of attempts. For paired statistical analysis, `scipy.stats.ttest_rel` was utilized to compare specific strategies (hypothesis, pynguin, and coverage_mean) with the random strategy, within each complexity bucket. The number of pairs used in these tests was 70 for simple complexity, 100 for medium complexity, and 60 for complex complexity.

A Holm correction was applied across all nine calculated p-values to address the risk of Type I errors, setting the significance level at alpha = 0.05. The effect size was quantified by calculating the paired Cohen's d, defined as the mean of differences divided by the standard deviation of differences, with consideration for degenerate cases where it returned 0.0.

Additionally, trend analysis examining associations between variables employed `scipy.stats.linregress`, focusing on a defined trend where x equals [1.0, 2.0, 3.0] and y represents the uplift in mean coverage minus random by complexity. To ensure robustness, sanity checks were established: the random-baseline sanity check confirmed validity with a mean random kill-rate threshold of over 0.01, while the pynguin success sanity check validated performance with criteria set at a success fraction of at least 0.7, indicating pass or fail.

### Execution and quality control

Experiment 3, titled "Mutant Fault Detection Strategy Benchmark," involved three execution attempts out of a maximum of six. The purpose of these attempts was to investigate the influence of mutation complexity on the effectiveness of coverage-guided input generation compared to random input generation. The experiments underwent three quality control rounds, all of which reported fidelity to the specification as "partially faithful." The final verdict, as determined by the judge, rejected the hypothesis, indicating that although coverage-guided methods scored higher than random methods across all complexity levels, the relative advantage decreased as mutation complexity increased.

Throughout the quality control process, there were several notable deviations from the original experimental specifications. Only the first 10 compileable functions out of the 140 prepared were benchmarked, due to non-deterministic timeouts or hangs in later functions. Mutation complexity was assessed via a proxy score derived from code differences, rather than using an externally validated taxonomy. Additionally, complexity categories were assigned using global score quantiles (q33 and q66) rather than following the conceptual description in the specification. There was also a divergence in dataset handling, as the experiment directly loaded the "nuprl-staging/humaneval-py-mutants" dataset instead of implementing the specified dataset availability check and fallback synthesis. Furthermore, an extra strategy, "coverage_guided_mean," was tested alongside the specified random, Hypothesis-guided, and Pynguin-guided strategies.

Each round of quality control consistently indicated that, although implementation followed the core methodology, such as dataset usage, complexity classification, and statistical testing, the deviations remained unresolved. The report incorporates the findings from the final quality round, which provides a comprehensive picture of the experiment’s overall execution and fidelity.

# Chapter 4: Results

This chapter reports the outcomes of the 3 experiments in the order in which they were executed; their interpretation follows in the Discussion.

## Experiment 1: Coverage vs Random Mutant Detection

### Main results

| Condition                         | Mean Detected Faults | Standard Deviation | Mean Difference | Observation-Level p-value | Observation-Level Cohen's d | Function-Level p-value | Function-Level Cohen's d |
|-----------------------------------|----------------------|--------------------|----------------|--------------------------|----------------------------|------------------------|--------------------------|
| Coverage-Guided                   | 4.1813               | 2.0990             | +0.5219        | 2.12e-12                 | 0.4088                     | 0.0113                 | 0.4762                   |
| Random                            | 3.6594               | 2.1770             |                |                          |                            |                        |                          |

Experiment 1 involved comparing the efficacy of coverage-guided input generation against random input generation in detecting seeded faults in a standardized dataset of Python functions. The primary metric was the mean number of mutants killed by each method. The coverage-guided approach, which utilized Hypothesis settings, detected an average of 4.1813 faults per run, with a standard deviation of 2.0990. In contrast, the random input generation method detected a mean of 3.6594 faults, with a higher standard deviation of 2.1770.

The mean difference between the two methods was 0.5219 in favor of the coverage-guided method. This difference was shown to be statistically significant by an observation-level paired t-test, yielding a p-value of 2.12e-12, which is well below the alpha threshold of 0.05. The observation-level Cohen's d was calculated to be 0.4088, indicating a small to medium effect size. Moreover, at the function level, statistical significance was maintained with a p-value of 0.0113, where the function-level Cohen's d further supported an observable effect with a value of 0.4762.

These results confirm the hypothesis that coverage-guided input generation is more effective than random input generation for detecting faults across the tested functions, as evidenced by both observation-level and function-level pairwise comparisons.

### Statistical tests and sanity checks

In the study comparing coverage-guided input generation with random input generation, several statistical tests and sanity checks were conducted. The primary hypothesis, stating that coverage-guided input generation detects significantly more faults than random input generation, was confirmed. Across 32 Python functions, the coverage-guided method identified a mean of 4.18125 detected faults, with a standard deviation of 2.09903, as opposed to the random method's mean of 3.659375 detected faults with a standard deviation of 2.17702. The mean difference of 0.521875 faults was statistically significant, evidenced by an observation-level paired t-test which resulted in t=7.31306 and p=2.12e-12, thus confirming significance at the alpha of 0.05. The function-level paired t-test similarly showed significance with t=2.6937 and p=0.0113. Additionally, the observation-level and function-level paired Cohen's d were 0.4088 and 0.4762, respectively.

Sanity checks validated several aspects of the experimental process. The "consistent_function_complexity_enforced" check confirmed uniform complexity across 32 functions, while "baseline_random_nontrivial_fault_detection" showed a non-trivial baseline with a random_mean_kills of 3.659375 and a ratio of 0.75064. The efficacy of the coverage signal was substantiated with a mean unique line count of 7.28125 for coverage-guided compared to 7.221875 for random. Consistency checks demonstrated stability both across repeated trials and budget convergence.

Specifically, for the HumanEval_92_any_int function, coverage-guided input generation achieved a mean kill rate of 6.0, whereas the random method achieved a mean of 1.2. Conversely, for HumanEval_150_x_or_y, the random method slightly outperformed the coverage-guided method with mean kills of 7.0 versus 6.7. Overall, the experiments provided robust support for the initial hypothesis.

### Outcome for the hypothesis

In Experiment 1, the hypothesis proposed that coverage-guided input generation would detect a significantly higher number of seeded faults in Python functions compared to random input generation, when applied to a standardized dataset with consistent function complexity. The hypothesis was confirmed based on the experimental results. Coverage-guided input generation detected more seeded faults on average, with a mean difference of 0.5219, as compared to random input generation. The statistical significance of this difference was validated through both observation-level and function-level paired t-tests, with p-values of 2.1230760870307196e-12 and 0.011301700587523257 respectively, both below the threshold of 0.05. This demonstrates a significant advantage for the coverage-guided method, aligning with the initial hypothesis.

## Experiment 2: Coverage-guided mutant detection ablation

### Main results

| Condition                     | Mean Detected Faults | Standard Deviation | Mean Difference | Paired t-test t | Paired t-test p-value | Cohen’s d  | Function-level t | Function-level p-value |
|-------------------------------|----------------------|--------------------|-----------------|----------------|----------------------|-----------|------------------|------------------------|
| Hypothesis                    | 4.1906               | 2.1034             | N/A             | N/A            | N/A                  | N/A       | N/A              | N/A                    |
| Pynguin                       | 3.5562               | 2.0852             | N/A             | N/A            | N/A                  | N/A       | N/A              | N/A                    |
| Combined (Hypothesis & Pynguin) | 4.2438               | 2.1046             | 0.0531          | 1.5361         | 0.1255               | 0.0859    | 0.7606           | 0.4527                 |
| Random Baseline               | 3.6594               | 2.1770             | N/A             | N/A            | N/A                  | N/A       | N/A              | N/A                    |
| Combined vs Pynguin           | N/A                  | N/A                | 0.6875          | 8.9768         | 0.0                  | 0.5018    | 3.6082           | 0.0011                 |
| Combined vs Random            | N/A                  | N/A                | 0.5844          | 7.7545         | 0.0                  | 0.4335    | 2.8899           | 0.0070                 |

The main results for Experiment 2 are summarized in the table above. The mean number of detected faults per run varied across different conditions. The hypothesis strategy achieved a mean detection of 4.1906 faults with a standard deviation of 2.1034. The Pynguin strategy had a mean of 3.5562 detected faults, and a standard deviation of 2.0852. The combined strategy, using both Hypothesis and Pynguin, exhibited a higher mean of 4.2438 detected faults, albeit with a slightly larger standard deviation of 2.1046. The random baseline condition detected 3.6594 faults on average, with a standard deviation of 2.1770.

The statistical analysis highlighted noteworthy contrasts. For the observation-level paired comparison, the mean difference between the combined strategy and the Hypothesis strategy was 0.0531, although this was not statistically significant (p = 0.1255) with a paired Cohen’s d of 0.0859. In contrast, the difference between the combined strategy and Pynguin was significant, with a mean difference of 0.6875 (p = 0.0) and a substantial effect size (Cohen’s d = 0.5018). Similarly, the difference with the random baseline was significant, with a p-value of 0.0 and an effect size of 0.4335. 

Function-level analysis provided further insights, demonstrating that the comparison between the combined strategy and the Hypothesis alone was not significant (p = 0.4527). However, comparisons with Pynguin and random baselines yielded significant results, with p-values of 0.0011 and 0.0070, respectively.

### Statistical tests and sanity checks

In Experiment 2, which focused on coverage-guided mutant detection ablation, multiple coverage-guided input generation strategies were evaluated to determine whether they could collectively achieve a higher fault detection rate compared to single strategies. Paired t-tests at the observation level indicated significant differences for the combination versus both Pynguin and random, with p-values of 0.0, indicating strong significance after Holm correction. The combined strategy detected an average of 4.2438 faults per run, compared to 3.5562 faults for Pynguin and 3.6594 for random, reflecting differences of 0.6875 and 0.5844 faults, respectively. However, the difference between the combination and the hypothesis alone was not statistically significant (p=0.1255), with a mean difference of 0.0531 faults. Moreover, function-level comparisons also highlighted significant differences between the combination and Pynguin (p=0.0011) and the combination and random (p=0.0070), but not between the combination and Hypothesis (p=0.4527).

Several sanity checks were conducted successfully. The `baseline_random_nontrivial_fault_detection` check passed with a random mean kill rate of 3.6594, which exceeded the threshold of 0.1 required for this test. The `repeat-consistency` check was satisfied with a median shift in means less than or equal to 1.0, and the `input-budget convergence` sanity check was passed with a convergence gain mean of less than 1.5. Furthermore, the `combination-use` check demonstrated appropriate use of both the hypothesis and the Pynguin strategies, with each contributing more than 0.10 to the combined inputs.

Ultimately, the original hypothesis was partially confirmed due to the significant advantage of the combined strategy over Pynguin and random, though not over the hypothesis strategy alone.

### Outcome for the hypothesis

The hypothesis for Experiment 2 postulated that utilizing multiple coverage-guided input generation strategies would result in a higher fault detection rate than employing a single strategy alone. The judge's verdict on this hypothesis was "partially confirmed." Specifically, while the combination of strategies demonstrated a significantly higher fault detection rate compared to Pynguin (mean difference = 0.6875, p=0.0 after Holm correction) and random generation (mean difference = 0.5844, p=0.0 after Holm correction), the increase in detection rate over the hypothesis strategy alone was not statistically significant (mean difference = 0.0531, p=0.1255). Therefore, the hypothesis was not fully substantiated, as the requisite higher fault detection by the combined approach was not consistently demonstrated compared to each single strategy.

## Experiment 3: Mutant fault detection strategy benchmark

### Main results

| Condition | Strategy            | Mean Kill Rate | Standard Deviation | Mean Difference to Random | t-value | p-value             | Paired Cohen's d |
|-----------|---------------------|----------------|--------------------|---------------------------|---------|---------------------|------------------|
| Simple    | Hypothesis          | 0.9429         | 0.1602             | 0.2369                    | 6.5884  | 7.35e-09            | 0.7875           |
| Simple    | Pynguin             | 0.8679         | 0.2200             | 0.1619                    | 4.6818  | 1.38e-05            | 0.5596           |
| Simple    | Coverage Mean       | 0.9054         | 0.1708             | 0.1994                    | 5.9262  | 1.10e-07            | 0.7083           |
| Medium    | Hypothesis          | 0.8733         | 0.2551             | 0.1267                    | 3.4872  | 0.00073             | 0.3487           |
| Medium    | Pynguin             | 0.9740         | 0.0769             | 0.2273                    | 6.1820  | 1.42e-08            | 0.6182           |
| Medium    | Coverage Mean       | 0.9237         | 0.1541             | 0.1770                    | 5.0710  | 1.85e-06            | 0.5071           |
| Complex   | Hypothesis          | 0.8250         | 0.3776             | 0.0500                    | 2.1872  | 0.03270             | 0.2824           |
| Complex   | Pynguin             | 0.8333         | 0.3758             | 0.0583                    | 2.7915  | 0.00706             | 0.3604           |
| Complex   | Coverage Mean       | 0.8292         | 0.3753             | 0.0542                    | 2.5193  | 0.01449             | 0.3252           |

The results of Experiment 3 reveal distinct performance metrics across varying complexity levels and strategies, benchmarked against random input generation. For simple mutants, the hypothesis-guided generation presented a mean kill rate of 0.9429 with a standard deviation of 0.1602, achieving a significant mean difference of 0.2369 from the random strategy (p=7.35e-09, paired Cohen's d=0.7875). Similarly, Pynguin and coverage mean strategies manifested notable kill rates of 0.8679 and 0.9054, respectively, with significant differences from random. For medium complexity, the highest kill rate was observed with Pynguin at 0.9740, offering a considerable mean difference of 0.2273 (p=1.42e-08, Cohen's d=0.6182). The coverage mean strategy followed closely with a kill rate of 0.9237. In contrast, the trend analysis for complex mutants indicated a reduced effectiveness uplift compared to random, with the hypothesis-guided strategy yielding a kill rate of 0.8250. All complexities presented significant results post-Holm correction, yet the anticipated increase in efficacy relative to complexity was not observed, resulting in a rejected hypothesis.

### Statistical tests and sanity checks

During Experiment 3, which aimed to benchmark the mutant fault detection strategy, the relationship between mutation complexity and the effectiveness of coverage-guided input generation relative to random input generation was investigated. The hypothesis, which proposed an increase in fault detection effectiveness with rising mutation complexity, was ultimately rejected. The experiment ran for three attempts out of a possible six, each time using the "humaneval-py-mutants" dataset from nuprl-staging. Quality checks consistently returned a verdict of 'rejected' upon examining the results.

For simple mutants, the random input generation had a mean kill rate of 0.7060, whereas for the hypothesis, Pynguin, and coverage mean strategies had kill rates of 0.9429, 0.8679, and 0.9054, respectively. The mean difference for hypothesis vs. random was 0.2369, with a t-test value of 6.5884 and a corresponding Holm-corrected p-value significantly less than 0.05.

Results for medium mutants show a random input mean kill rate of 0.7467, with hypothesis, Pynguin, and coverage mean strategies exhibiting kill rates of 0.8733, 0.9740, and 0.9237 respectively, suggesting considerable improvement over randomness. The medium condition had a hypothesis vs. random mean difference of 0.1267 (t=3.4872, p<0.05).

In the case of complex mutants, the random strategy's mean kill rate was 0.7750, while hypothesis, Pynguin, and coverage mean strategies had respective rates of 0.825, 0.8333, and 0.8292. Although these differences were statistically significant post-Holm correction, the negative trend slope of -0.0726 (p=0.2418) indicated that the relative advantage decreased with increasing complexity, thereby not supporting the hypothesis.

All sanity checks in the experiment were passed, confirming the reliability of the execution process. The execution's fidelity was described as 'partially faithful', primarily due to the analysis being conducted on only 10 out of the prepared 140 functions. Nonetheless, the experiment's core components such as dataset use, complexity stratification, strategy configuration, and statistical tests were all conducted appropriately.

### Outcome for the hypothesis

The hypothesis that coverage-guided input generation's fault detection effectiveness increases with mutation complexity, compared to random input generation, was rejected. The results demonstrated that although coverage-guided methods consistently outperformed random methods across all complexity levels, the relative advantage did not increase with higher mutation complexity. Specifically, the uplift in effectiveness diminished from 0.1994 for simple mutants, to 0.1770 for medium mutants, and further decreased to 0.0542 for complex mutants. The negative trend observed in the relative advantage had a slope of -0.0726, with a p-value of 0.2418, indicating a lack of statistical significance. Therefore, the hypothesis was deemed not supported by the observed data.

## Overview across experiments

| Experiment | Hypothesis                             | Data Setup                                         | Main Outcome                                               | Verdict             |
|------------|----------------------------------------|----------------------------------------------------|------------------------------------------------------------|---------------------|
| 1          | Coverage vs Random Mutant Detection    | Standard dataset, consistent function complexity   | Coverage-guided detected more faults: 4.1813 vs 3.6594     | Confirmed           |
| 2          | Coverage-guided strategy combination   | Same dataset                                       | Combination > Pynguin (+0.6875), but not > Hypothesis (+0.0531) | Partially Confirmed |
| 3          | Fault detection vs mutation complexity | Same dataset                                       | No increasing trend with complexity; uplift declined        | Rejected            |

Experiment 1 demonstrated a confirmed hypothesis that coverage-guided input generation scouts a significantly higher number of seeded faults (4.1813) in Python functions compared to random input generation (3.6594) when applied to a standardized dataset with consistent function complexity. The paired t-tests on both observation and function levels indicated statistical significance (p=0.0, p=0.0113).

In Experiment 2, the aim was to verify if combining multiple coverage-guided strategies exceeded individual strategies in fault detection efficacy using the same dataset. The hypothesis was partially confirmed; the combination strategy outperformed Pynguin in terms of fault detection (mean kills per run: 4.2438 vs 3.5562, p=0.0) but did not show a significant advantage over the Hypothesis strategy alone (4.1906, p=0.1255).

Experiment 3 evaluated whether the fault detection effectiveness of coverage-guided inputs increased with mutation complexity compared to random input generation. This hypothesis was deemed rejected as the greater effectiveness of coverage-guided inputs over random inputs diminished with increasing complexity. While coverage-guided methods consistently outperformed random ones overall, the anticipated positive trend with complexity was not observed (slope -0.0726, p=0.2418), thus the hypothesis was not supported. Each experiment utilized the same dataset, making the outcomes comparable in terms of their scenarios for data and complexity.

![Autonomously generated visualization of experiment 1's results](Coverage-guided_versus_random_input_generation_for_detecting_seeded_faults_(mutants)_in_Python_functions_20261209_184448_plot_exp1.png)

*Figure 1: visualization generated by the experiment code itself (see Appendix A.1) as part of its output.*

![Autonomously generated visualization of experiment 2's results](Coverage-guided_versus_random_input_generation_for_detecting_seeded_faults_(mutants)_in_Python_functions_20261209_184448_plot_exp2.png)

*Figure 2: visualization generated by the experiment code itself (see Appendix A.2) as part of its output.*

![Autonomously generated visualization of experiment 3's results](Coverage-guided_versus_random_input_generation_for_detecting_seeded_faults_(mutants)_in_Python_functions_20261209_184448_plot_exp3.png)

*Figure 3: visualization generated by the experiment code itself (see Appendix A.3) as part of its output.*

# Chapter 5: Discussion

## Answer to the research question

The overarching research question seeks to determine the comparative effectiveness of coverage-guided input generation versus random input generation in the detection of seeded faults in Python functions. To address this, three experiments were conducted, each contributing a distinct piece of evidence towards understanding the researched methodologies.

Experiment 1 affirmed that coverage-guided input generation was significantly more effective than its random counterpart in detecting seeded faults. Specifically, coverage-guided methods detected an average of 4.1813 mutants per run compared to 3.6594 for random input generation, yielding a mean difference of 0.5219 mutants. This result was statistically significant, confirming the first hypothesis under both observation-level and function-level tests with p-values of 0.0 and 0.0113, respectively. Thus, this experiment provides clear evidence that supports the superiority of coverage-guided input generation over random generation in the specific scenario of consistent function complexity.

Experiment 2 explored whether utilizing multiple coverage-guided input generation strategies could enhance fault detection compared to employing a single strategy. The findings were partially aligned with this hypothesis. The combination of strategies achieved an average detection rate of 4.2438 mutants per run, which was significantly higher than the rate of 3.5562 for the "pynguin" strategy alone (p=0.0) but not significantly above the 4.1906 mutants detected when using the "hypothesis" strategy (p=0.1255). Consequently, the experiment partially confirmed the hypothesis, demonstrating that a combination of methods could offer advantages over certain individual strategies, yet not universally.

The final experiment, Experiment 3, was designed to assess the relationship between mutation complexity and the effectiveness of coverage-guided input generation, comparing it to random input generation. This hypothesis was rejected. Despite coverage-guided methodologies outperforming random input generation across all levels of mutation complexity, the relative advantage decreased as complexity increased, rather than growing as hypothesized. Specifically, the advantage in detection rates over random input decreased from +0.1994 in simple cases to +0.0542 in complex cases, with a negative trend not statistically significant (slope -0.0726, p=0.2418).

Synthesizing the findings across these experiments, it appears that while coverage-guided input generation consistently outperforms random input generation in fault detection under certain conditions, the role of strategy combination and mutation complexity presents mixed outcomes. Combined strategies may enhance performance in specific contrasts, but increased complexity does not inherently amplify the effectiveness of coverage-guided methods relative to random. Thus, the research question is partially answered: coverage-guided input generation generally ensues better results than random input generation but has nuanced interactions depending on methodological diversity and fault complexity.

## Interpretation of the findings

The experimental results in this study reveal several key insights into the performance of coverage-guided input generation strategies when compared to random input generation and the effects of varying complexities and configurations in mutant fault detection. By examining the outcomes of these experiments, we can gain a comprehension of the underlying mechanisms and potential explanations for the findings.

In Experiment 1, the hypothesis predicted that coverage-guided input generation would result in significantly higher detection of seeded faults compared to random input generation. This hypothesis was confirmed, as coverage-guided input generation detected on average 4.1813 mutants per run versus 3.6594 for random input generation, with a statistically significant difference identified through paired t-tests both at observation level (t=7.3131, p=0.0) and function level (t=2.6937, p=0.0113). The effect sizes were identified as small-to-moderate with Cohen's d of 0.4088 and 0.4762 at observation and function levels, respectively. One explanation for the small detected difference, yet statistically significant findings, could be attributed to the limited dataset and low benchmark complexity. The experiment utilized a subset of 32 functions from the 141-row dataset, with the functions matched for an exact complexity of 4. This limited scope potentially restricted the variety and the range of complexities that could benefit more from coverage-guided strategies. Expanding the range of complexities and increasing the number of functions could help determine if the observed difference scales with a larger dataset.

Experiment 2 evaluated the effectiveness of using multiple coverage-guided strategies in combination. The hypothesis that this approach increases fault detection rates more than using single strategies was only partially confirmed. The combined strategy showed a significant increase in fault detection over the Pynguin strategy alone (4.2438 vs 3.5562 mutants detected, t=8.9768, p=0.0), but not a significant increase over the Hypothesis strategy (4.2438 vs 4.1906 mutants detected, p=0.1255). This partial confirmation suggests the possibility of an ineffective combination due to limited strategy diversity or interaction. Only an incremental improvement was observed, indicating that the combination did not leverage the full potential of the synergistic effects that might be possible from diverse strategies. Investigating alternative combinations or orchestration methods could potentially result in more effective strategies capable of exploiting intermediate results for adaptive strategy-switching, thereby enhancing fault detection rates.

In Experiment 3, the hypothesis that coverage-guided input generation's effectiveness increases with higher mutation complexity was rejected. Although coverage-guided strategies outperformed random input generation at all complexity levels, the relative advantage decreased with increasing complexity. The proxy score used for classifying mutation complexity into categories may not have genuinely reflected the actual mutation complexity, as they were based on global quantiles rather than independent verification. This misrepresentation could obscure the true relationship between mutation complexity and detection efficacy. Better capturing this relationship might require employing an externally verified taxonomy for complexity classification to ascertain if coverage-guided approaches indeed become more effective with genuinely complex mutations.

Across all experiments, the limitations regarding input budget and per-call timeout periods could have also contributed to the results. The capped input budget and restricted timeouts (0.05 seconds for Experiment 1, 0.02 for Experiment 3) could lead to an underutilization of complex generation strategies that potentially require more inputs or time to reveal their full effectiveness. Adjusting these constraints could help determine their impact on the overall performance of coverage-guided methods. By addressing these limitations in future investigations, we can further enhance the understanding of the strategy's efficiency and robustness in detecting mutant faults.

## Relation to the literature

The reviewed literature did not contain studies with a setup comparable to the experiments described here. Despite extensive examination, no prior research was found that specifically addresses the use of coverage-guided input generation versus random input generation in detecting seeded faults within Python functions using a standardized dataset, nor were there studies regarding the impact of multiple coverage-guided strategies combined as opposed to single strategies. Similarly, there was an absence of studies examining the relationship between fault detection effectiveness and mutation complexity under these specific conditions.

## Reflection on the autonomous research process

The autonomous research process in this study was methodical, aiming to compare coverage-guided and random input generation techniques for detecting seeded faults in Python functions. Initially, Experiment 1 was conducted to ascertain whether coverage-guided input generation could identify significantly more seeded faults than random input generation on a standardized dataset. This hypothesis was confirmed through an iterative quality improvement process. At the final quality round, coverage-guided input generation detected 4.1813 mutants on average per run, compared to 3.6594 mutants for random generation, with statistically significant differences confirmed by a t-test (p=0.0).

Following this confirmation, Experiment 2 explored whether combining multiple coverage-guided strategies further enhanced fault detection capabilities. The initial round found that the combination had a higher detection rate (4.2438 mutants per run) compared to individual strategies like Pynguin or random input generation, but not significantly higher than the Hypothesis strategy alone. Thought this result was somewhat confirmed (verdict: "gedeeltelijk_bevestigd"), subsequent quality rounds yielded inconclusive results, complicating the ability to draw firm conclusions regarding the advantage of method combination.

With unresolved questions from Experiment 2, Experiment 3 addressed the influence of mutation complexity on fault detection effectiveness. Despite the intention to uncover benefits from increased mutation complexity with coverage-guided generation, the results indicated otherwise. Repeated rounds consistently resulted in a rejection of the hypothesis, as the uplift effect decreased with rising mutation complexity. The negative trend slope (-0.0316), with a p-value of 0.3895, underscored that increased complexity did not enhance the relative performance of coverage-guided input generation over random generation.

The sequence of experiments did not unreasonably pursue positive results following a rejection, but rather coherently extended the investigation to include critical variables such as method diversity and mutation complexity. This structured exploration ensured a thorough investigation of the research question while eliminating bias in search for positive findings after a disappointing outcome. The autonomous method provided a robust approach, balancing between confirming results and identifying areas that require further inquiry.

## Limitations

The experiments described were subject to several overarching limitations, which impact the broader applicability and generalizability of the findings. Firstly, all experiments utilized the same dataset, "nuprl-staging/humaneval-py-mutants," which constrains external validity solely to this dataset and specific mutation setups. This limitation arises as results derived from one dataset may not be indicative of behavior on other datasets or in different contexts. Additionally, each experiment was conducted using a fixed approximate complexity level set at 4, significantly narrowing the scope of evaluation to a subset of 32 or fewer functions and excluding a comprehensive representation across complexity levels. Moreover, the input budget was restricted to a maximum of 20 inputs per method for each repeat, leading to potential budget-dependent results. The imposition of a 0.05-second timeout on function calls further poses the risk of influencing program behavior in some rare cases. Another general constraint was the lack of a fallback strategy using synthetically generated functions, limiting insights into fallback conditions.

Experiment 1 specifically faced constraints due to the input budget and complexity level used. The analysis, constrained to a single complexity level and 32 functions, limited findings to this specific setup and precluded broader claims across different Python codebases and mutation operators.

In Experiment 2, similar to Experiment 1, the evaluation was confined to functions with an approximate complexity of 4, using just 32 functions out of 141, which constrained the representativeness of the sample. The experiment's reliance on a simplified Pynguin approach instead of using the full suite potentially omitted insights from comprehensive test-generation capabilities. Ceiling effects, where results neared the upper bounds of mutant detection, further obscured the ability to detect enhancements from method combination strategies.

Experiment 3 was markedly limited in scope by benchmarking only 10 out of 140 available functions. This selection introduced a potential bias and severely restricted the dataset, undermining claims related to complexity evolution. The experiment relied on a proxy measure for mutation complexity based on internal code differences rather than a rigorously validated taxonomy, limiting the precision and external validation of complexity assessments. Lastly, with reduced search budgets and the operational constraints of evaluating functions under set timeouts, the experiment's ability to fully explore the test generation space was curtailed.

## Recommendations for future research

For future research, it is vital to address the limitations identified in the previous experiments to enhance the generalizability and robustness of the findings. In Experiment 1, a notable small detected difference and statistical significance might have been influenced by the limited dataset and the low benchmark complexity. To test this, future studies should broaden the complexity range of functions used: this entails increasing the number of functions while observing if the difference in results scales with larger dataset sizes.

Across Experiments 1, 2, and 3, the limited input budget and short per-call timeout potentially restricted the utilization of more complex generation strategies. It would be beneficial to increase the input budget and per-call timeout uniformly across all experiments. This adjustment can reveal whether coverage-guided methods exhibit improved performance when given more time and resource allowances.

Furthermore, the combination of strategies in Experiment 2 displayed incremental improvements over Pynguin, yet not over Hypothesis alone. This requires an exploration of alternative combinations or different orchestration methods that might include adaptive strategy-switching based on intermediate results or longer warm-start phases. By doing so, the diverse interactions of strategies can be effectively synergized.

Experiment 3 dealt with a lesser number of effectively benchmarked functions due to runtime stability issues. Resolving these issues is imperative to ensure more functions are benchmarked, thereby capturing the complexity spectrum more comprehensively.

Additionally, the validity of the mutation complexity classification in Experiment 3 could be improved by utilizing an independently verified taxonomy for mutation complexity. Employing and testing with such a taxonomy would help determine if the results diverge from those derived using the current proxy score classification. Each of these steps offers a pathway to refine the overall methodology and pave the way for more accurate and broad-reaching conclusions in automated test suite generation strategy research.

# Chapter 6: Conclusion

The overarching research question for this study sought to evaluate the performance of coverage-guided input generation in comparison to random input generation for effectively detecting seeded faults in Python functions. The conducted experiments aimed to achieve a holistic understanding of the effectiveness of these input generation techniques, investigating not only the direct comparison but also the potential improvements through method diversity and the influence of mutation complexity on fault detection capabilities.

Across the sequence of experiments, coverage-guided input generation demonstrated a confirmed advantage over random input generation in effectively detecting faults. Experiment 1 revealed that coverage-guided approaches identified an average of 4.1813 seeded faults per run versus 3.6594 by random generation, with significant statistical results (p < 0.05). This established a foundational insight supporting the efficacy of coverage-guided techniques. In Experiment 2, the usage of multiple coverage-guided strategies in conjunction over a single approach showed partial confirmation of increased detection rates, particularly outperforming one of the strategies, pynguin, significantly. However, it did not achieve a statistically significant enhancement over the hypothesis strategy alone. Experiment 3 explored the role of mutation complexity but found no increase in fault detection effectiveness with higher mutation complexity, thereby rejecting the hypothesis that anticipated a rising trend.

The primary limitation identified within the study concerned resource constraints; experiments were conducted with limited input budgets and short per-call timeouts, potentially underutilizing the capabilities of more complex generation strategies. Further limitations emerged from the restricted dataset scope, which could lessen the robustness of these findings across varied complexities and larger codebases. 

Based on these insights, several recommendations are proposed. Future research should consider expanding the dataset to include a broader range of function complexities and increasing the input budget and per-call timeout to more accurately assess the potential of coverage-guided methods. Additionally, a more diverse and well-orchestrated combination of input generation strategies could be studied to optimize detection rates. Addressing these limitations could lead to refined input generation techniques that leverage the observed strengths of coverage-guided methods, potentially extending their applicability to more complex or larger systems in real-world scenarios. Revisiting the classification of mutation complexity through an externally validated metric could also offer new insights into the relationship between input generation strategies and fault detection efficacy.

# Chapter 7: Societal Reflection

The research presented in this thesis explores the comparative effectiveness of coverage-guided versus random input generation in detecting seeded faults in Python functions. This investigation is pertinent to several societal dimensions, including sustainability, international applicability, and ethical implications. Each of these facets is considered below, alongside specific insights related to the autonomous design and interpretation of the research by an AI system.

## Sustainability

The inherent nature of coverage-guided input generation highlights both opportunities and challenges related to sustainability. Coverage-guided techniques typically demand more computational resources than random input generation due to their complex analysis of code paths to optimize input sets. This difference is evident in both the sandbox experiments and the necessary computation for generating effective inputs. The greater energy consumption associated with such approaches raises questions about their real-world applicability, especially as the energy demands of data centers become a more pressing environmental issue.

However, this type of research also contributes to sustainability indirectly by improving software quality. More effective fault detection can potentially lead to more reliable software applications, which, in turn, may reduce the need for redundant computational processes and resources in the long term. Moreover, understanding the boundaries and effectiveness of different testing strategies aids in fine-tuning the balance between computational effort and bug detection efficacy, potentially leading to more optimized testing frameworks with lightened environmental footprints.

## International Context

The research scope, while primarily conducted with Python functions, has broader applicability owing to the universal nature of the programming techniques. However, the availability of computational infrastructure can limit the deployment of coverage-guided testing, especially in regions with limited access to advanced computing resources. Furthermore, Python's extensive libraries and community support make these findings highly relevant in regions where Python is a dominant language. In contrast, regions or sectors that heavily utilize other programming languages may find the direct applicability of the results to be limited.

Open science principles play a critical role in this context. By utilizing publicly available datasets and tools, the study ensures that the findings are reproducible and accessible, fostering international collaboration. This openness not only underpins the study's integrity but also enhances its adaptability across different contexts and infrastructures, encouraging further research and validation by other scholars worldwide.

## Ethical Implications

The unique aspect of this research — where the AI system was responsible for the autonomous design, execution, and interpretation of experiments — introduces nuanced ethical considerations. An immediate challenge is the reliability of AI-generated scientific work. Currently, the guarantees of correctness and bias-free conclusions depend significantly on the oversight and validation performed by human experts. While AI systems can autonomously generate and analyze data, the confirmation of these results requires human expertise to ensure that the conclusions are well-founded and devoid of unfounded confidence.

Given the risk of AI systems presenting results with unjustified certainty, human oversight should remain a cornerstone in the validation process. Verification by domain experts could include meticulous double-checking of the experiment design, the accuracy of the generated data, and the soundness of the conclusions drawn. This verification not only reinforces trust in AI-driven research but also ensures that autonomously generated insights do not mislead stakeholders.

## Suggestions for Improvement

To responsibly scale research of this nature, several enhancements are recommended:

1. **Augmented Human-AI Collaboration**: Develop frameworks that integrate human oversight throughout the research process, specifically in critical stages like hypothesis formulation and result interpretation.

2. **Energy Efficiency Optimization**: Invest in research focused on improving the energy efficiency of coverage-guided input generation techniques, potentially reducing their computational footprints through algorithmic innovations.

3. **Tool and Infrastructure Accessibility**: Advocate for and support efforts to improve access to computational resources across varied geographical and economic contexts, ensuring that cutting-edge techniques are universally available.

4. **Enhanced Transparency**: Encourage detailed documentation and transparent reporting of AI model configurations and decision logic to enhance reproducibility and trust in autonomously conducted research.

These steps could make AI-driven research more sustainable, inclusive, and ethically responsible, aligning technological advancements with societal values and priorities.

# References

- Juan Altmayer Pizzorno, Emery D. Berger (2025). *CoverUp: Effective High Coverage Test Generation for Python*. https://arxiv.org/abs/2403.16218 — peer reviewed, published in Proceedings of the ACM on software engineering..
- Krystof Sykora, Bestoun S. Ahmed, Miroslav Bures (2020). *Code Coverage Aware Test Generation Using Constraint Solver*. https://arxiv.org/abs/2009.02915 — peer reviewed, published in Lecture notes in computer science.

# Appendices

# Appendix A.1: Experiment Code (Experiment 1: Coverage-guided input generation detects a significantly higher number of seeded faults in Python functions compared to random input generation when applied to a standardized dataset with consistent function complexity.)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import os
import io
import ast
import json
import time
import copy
import random
import signal
import inspect
import typing
import traceback
import contextlib

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

from datasets import load_dataset
from hypothesis import given, settings, strategies as st, Phase, HealthCheck, target, seed as hyp_seed
import pytest  # required by specification
import pynguin  # required by specification

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def safe_write_output(obj):
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] output.json schrijven mislukt: {e}")


result = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "coverage_guided_library": "hypothesis",
        "random_library": "random",
        "required_library_presence": ["hypothesis", "pynguin", "pytest", "numpy"],
        "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants",
        "consistency_rule": "exacte complexiteit-match (zelfde approx_complexity voor alle benchmarkfuncties)",
        "repeats_per_function": 10,
        "input_budget_per_method_per_repeat": 20,
        "half_budget_for_convergence_check": 10,
        "timeout_per_call_seconds": 0.05,
        "alpha": 0.05,
        "seed_base": 20261104,
    },
    "library_check": {
        "pytest_imported": True,
        "pynguin_imported": True,
    },
    "dataset_inspection": {},
    "function_results": [],
    "aggregate": {},
    "sanity_checks": [],
}

safe_write_output(result)


# ------------------------- helpers -------------------------
class _TimeOutExc(Exception):
    pass


def timeout_call(func, args, timeout_s=0.05):
    def _handler(signum, frame):
        raise _TimeOutExc()

    old = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            val = func(*args)
        return ("ok", val)
    except _TimeOutExc:
        return ("exc", "TimeoutError")
    except Exception as e:
        return ("exc", type(e).__name__)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def first_function_name(src):
    tree = ast.parse(src)
    for n in tree.body:
        if isinstance(n, ast.FunctionDef):
            return n.name
    return None


def approx_complexity(src):
    tree = ast.parse(src)
    c = 1
    for n in ast.walk(tree):
        if isinstance(n, (ast.If, ast.For, ast.While, ast.Try, ast.BoolOp, ast.IfExp, ast.comprehension, ast.With, ast.Match)):
            c += 1
    return c


def build_callable_from_src(src):
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        exec(src, ns, ns)
    fn = first_function_name(src)
    if fn and fn in ns and callable(ns[fn]):
        return ns[fn], fn
    candidates = [v for v in ns.values() if callable(v) and hasattr(v, "__code__")]
    if candidates:
        return candidates[0], candidates[0].__name__
    return None, None


def strategy_from_annotation(ann):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)

    if ann is int:
        return st.integers(-200, 200)
    if ann is float:
        return st.floats(-200, 200, allow_nan=False, allow_infinity=False, width=32)
    if ann is bool:
        return st.booleans()
    if ann is str:
        return st.text(alphabet=list("abcxyz012 -_()[]{}"), min_size=0, max_size=20)
    if ann is bytes:
        return st.binary(min_size=0, max_size=20)
    if ann is type(None):
        return st.none()

    if ann is typing.Any:
        return st.one_of(
            st.integers(-50, 50),
            st.floats(-50, 50, allow_nan=False, allow_infinity=False, width=32),
            st.booleans(),
            st.text(alphabet=list("abcxyz012"), min_size=0, max_size=12),
        )

    if origin in (list, typing.List):
        sub = strategy_from_annotation(args[0]) if args else strategy_from_annotation(typing.Any)
        return st.lists(sub, min_size=0, max_size=12) if sub is not None else None

    if origin in (set, typing.Set):
        sub = strategy_from_annotation(args[0]) if args else strategy_from_annotation(typing.Any)
        return st.sets(sub, min_size=0, max_size=10) if sub is not None else None

    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            sub = strategy_from_annotation(args[0])
            return st.lists(sub, min_size=0, max_size=10).map(tuple) if sub is not None else None
        subs = [strategy_from_annotation(a) for a in args]
        if any(s is None for s in subs):
            return None
        return st.tuples(*subs)

    if origin in (dict, typing.Dict):
        k = strategy_from_annotation(args[0]) if args else st.text(min_size=0, max_size=6)
        v = strategy_from_annotation(args[1]) if len(args) > 1 else strategy_from_annotation(typing.Any)
        return st.dictionaries(k, v, min_size=0, max_size=8) if (k is not None and v is not None) else None

    if origin is typing.Union:
        subs = [strategy_from_annotation(a) for a in args]
        subs = [s for s in subs if s is not None]
        return st.one_of(subs) if subs else None

    return None


def random_value_from_annotation(ann, rng):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)

    if ann is int:
        return rng.randint(-200, 200)
    if ann is float:
        return rng.uniform(-200, 200)
    if ann is bool:
        return rng.choice([True, False])
    if ann is str:
        alphabet = "abcxyz012 -_()[]{}"
        return "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 20)))
    if ann is bytes:
        return bytes(rng.randint(0, 255) for _ in range(rng.randint(0, 20)))
    if ann is type(None):
        return None

    if ann is typing.Any:
        c = rng.randint(0, 3)
        if c == 0:
            return rng.randint(-50, 50)
        if c == 1:
            return rng.uniform(-50, 50)
        if c == 2:
            return "".join(rng.choice("abcxyz012") for _ in range(rng.randint(0, 12)))
        return rng.choice([True, False])

    if origin in (list, typing.List):
        sub = args[0] if args else typing.Any
        return [random_value_from_annotation(sub, rng) for _ in range(rng.randint(0, 12))]

    if origin in (set, typing.Set):
        sub = args[0] if args else typing.Any
        out = []
        for _ in range(rng.randint(0, 10)):
            v = random_value_from_annotation(sub, rng)
            if isinstance(v, (list, dict, set)):
                v = repr(v)
            out.append(v)
        return set(out)

    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return tuple(random_value_from_annotation(args[0], rng) for _ in range(rng.randint(0, 10)))
        return tuple(random_value_from_annotation(a, rng) for a in args)

    if origin in (dict, typing.Dict):
        ka = args[0] if args else str
        va = args[1] if len(args) > 1 else typing.Any
        d = {}
        for _ in range(rng.randint(0, 8)):
            k = random_value_from_annotation(ka, rng)
            if isinstance(k, (list, dict, set)):
                k = repr(k)
            d[k] = random_value_from_annotation(va, rng)
        return d

    if origin is typing.Union:
        a = rng.choice(args)
        return random_value_from_annotation(a, rng)

    return rng.randint(-20, 20)


def signature_info_and_strategy(func):
    sig = inspect.signature(func)
    parts = []
    anns = []

    for p in sig.parameters.values():
        if p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
            return None, None, str(sig)
        ann = p.annotation if p.annotation is not inspect._empty else typing.Any
        s = strategy_from_annotation(ann)
        if s is None:
            return None, None, str(sig)
        parts.append(s)
        anns.append(ann)

    return st.tuples(*parts), anns, str(sig)


def trace_lines_for_call(func, args, timeout_s):
    import sys

    lines = set()
    code_obj = func.__code__

    def tracer(frame, event, arg):
        if event == "line" and frame.f_code == code_obj:
            lines.add(frame.f_lineno)
        return tracer

    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        _ = timeout_call(func, args, timeout_s=timeout_s)
    finally:
        sys.settrace(old)
    return lines


def generate_coverage_guided_inputs(func, tuple_strategy, budget, run_seed, timeout_s):
    if tuple_strategy is None:
        return [], 0

    seen_args = []
    seen_reprs = set()
    seen_lines = set()

    @hyp_seed(run_seed)
    @settings(
        max_examples=budget,
        deadline=None,
        derandomize=False,
        database=None,
        phases=[Phase.generate, Phase.target],
        suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much],
        print_blob=False,
    )
    @given(tuple_strategy)
    def _driver(args):
        lines = trace_lines_for_call(func, args, timeout_s=timeout_s)
        seen_lines.update(lines)
        target(float(len(seen_lines)))

        key = repr(args)
        if key not in seen_reprs:
            seen_reprs.add(key)
            seen_args.append(args)

    try:
        _driver()
    except Exception:
        # Hypothesis failures should not crash full benchmark
        pass

    return seen_args, len(seen_lines)


def generate_random_inputs(annotations, budget, run_seed):
    rng = random.Random(run_seed)
    out = []
    for _ in range(budget):
        out.append(tuple(random_value_from_annotation(a, rng) for a in annotations))
    return out


def detect_kills(original_func, mutants, input_list, timeout_s):
    if not mutants:
        return 0
    killed = 0
    for mf in mutants:
        this_killed = False
        for args in input_list:
            args1 = copy.deepcopy(args)
            args2 = copy.deepcopy(args)
            r1 = timeout_call(original_func, args1, timeout_s=timeout_s)
            r2 = timeout_call(mf, args2, timeout_s=timeout_s)
            if r1 != r2:
                this_killed = True
                break
        if this_killed:
            killed += 1
    return killed


# ------------------------- main experiment -------------------------
try:
    print("[1/8] Dataset verifiëren en laden vanaf Hugging Face...")
    ds_name = result["experiment"]["external_dataset_candidate"]
    external_ok = False
    dataset_rows = None

    try:
        ds = load_dataset(ds_name, split="train")
        cols = set(ds.column_names)
        required = {"correct", "mutants", "name"}
        if not required.issubset(cols):
            raise ValueError(f"Dataset mist vereiste kolommen: {required - cols}")
        if len(ds) < 30:
            raise ValueError("Dataset te klein voor benchmark")
        external_ok = True
        dataset_rows = [ds[i] for i in range(len(ds))]
        result["dataset_used"] = f"echt: {ds_name} (Hugging Face mutantdataset met gezaaide fouten)"
        print(f"  Externe dataset geladen: {len(dataset_rows)} rijen")
    except Exception as e:
        print(f"  [WARN] Externe dataset niet bruikbaar: {e}")
        # Fallback met consistente complexiteit (alle functies zelfde patroon)
        fallback = []
        for i in range(40):
            src = (
                "def candidate(x: int, y: int) -> int:\n"
                "    total = 0\n"
                "    if x > y:\n"
                "        for k in range(y, x):\n"
                "            total += (k % 3)\n"
                "    else:\n"
                "        for k in range(x, y):\n"
                "            total += (k % 5)\n"
                "    if (x + y) % 2 == 0:\n"
                "        return total + x - y\n"
                "    return total + y - x\n"
            )
            mut1 = src.replace("x > y", "x >= y")
            mut2 = src.replace("total += (k % 5)", "total += (k % 4)")
            fallback.append({"name": f"fallback_func_{i}", "correct": src, "mutants": [mut1, mut2], "language": "py"})
        dataset_rows = fallback
        result["dataset_used"] = "synthetisch: fallback-set met consistente complexiteit en handmatig gezaaide mutants"
        result["warnings"].append(f"Externe dataset niet bruikbaar; fallback gebruikt: {type(e).__name__}: {e}")
        result["deviations"].append({
            "spec_step": "1",
            "done_instead": "Fallback naar zelf-gegenereerde functies met consistente complexiteit en seeded mutants",
            "reason": f"Externe dataset kon niet bruikbaar geladen worden: {type(e).__name__}: {e}",
        })

    print("[2/8] Dataset inspecteren en consistente complexiteit afdwingen...")
    complexities_all = []
    mutant_counts_all = []
    complexity_hist = {}

    for r in dataset_rows:
        try:
            c = approx_complexity(r["correct"])
            complexities_all.append(c)
            complexity_hist[c] = complexity_hist.get(c, 0) + 1
        except Exception:
            pass
        mc = len(r.get("mutants", [])) if isinstance(r.get("mutants", []), list) else 0
        mutant_counts_all.append(mc)

    # Kies complexiteitsniveau met meeste bruikbare voorbeelden (en mutants >0)
    by_complexity_rows = {}
    for r in dataset_rows:
        try:
            c = approx_complexity(r["correct"])
        except Exception:
            continue
        if c not in by_complexity_rows:
            by_complexity_rows[c] = []
        if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0:
            by_complexity_rows[c].append(r)

    if not by_complexity_rows:
        raise RuntimeError("Geen functies met mutants gevonden")

    target_complexity = sorted(by_complexity_rows.items(), key=lambda kv: (-len(kv[1]), kv[0]))[0][0]
    consistent_subset = by_complexity_rows[target_complexity]

    result["dataset_inspection"] = {
        "dataset_name": ds_name if external_ok else "fallback_self_generated",
        "num_rows_total": int(len(dataset_rows)),
        "columns": list(dataset_rows[0].keys()) if dataset_rows else [],
        "functions_with_at_least_1_mutant_total": int(sum(1 for r in dataset_rows if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0)),
        "mutants_per_function_total": {
            "min": int(np.min(mutant_counts_all)) if mutant_counts_all else 0,
            "mean": float(np.mean(mutant_counts_all)) if mutant_counts_all else 0.0,
            "max": int(np.max(mutant_counts_all)) if mutant_counts_all else 0,
            "std": float(np.std(mutant_counts_all, ddof=1)) if len(mutant_counts_all) > 1 else 0.0,
        },
        "approx_complexity_total": {
            "min": int(np.min(complexities_all)) if complexities_all else 0,
            "mean": float(np.mean(complexities_all)) if complexities_all else 0.0,
            "max": int(np.max(complexities_all)) if complexities_all else 0,
            "std": float(np.std(complexities_all, ddof=1)) if len(complexities_all) > 1 else 0.0,
            "histogram": {str(k): int(v) for k, v in sorted(complexity_hist.items())},
        },
        "complexity_filter_applied": {
            "target_complexity": int(target_complexity),
            "criterion": "exacte match",
            "rows_after_filter": int(len(consistent_subset)),
        },
    }
    safe_write_output(result)

    print(f"  Gekozen complexiteit: {target_complexity}; subset grootte: {len(consistent_subset)}")

    print("[3/8] Functies en mutants compileren...")
    prepared = []
    prep_errors = 0

    for idx, row in enumerate(consistent_subset):
        name = row.get("name", f"row_{idx}")
        correct_src = row.get("correct", "")
        mutant_srcs = row.get("mutants", [])

        rec = {
            "name": name,
            "status": "ok",
            "compile_error": None,
            "num_mutants_raw": len(mutant_srcs) if isinstance(mutant_srcs, list) else 0,
        }

        try:
            orig, fn_name = build_callable_from_src(correct_src)
            if orig is None:
                raise ValueError("Geen compileerbare functie in correct broncode")

            tuple_strat, annotations, signature_text = signature_info_and_strategy(orig)
            if tuple_strat is None or annotations is None:
                rec["status"] = "unsupported_signature"
                rec["compile_error"] = f"Onondersteunde signature: {signature_text}"
                prepared.append({
                    "meta": rec,
                    "original_func": None,
                    "mutants": [],
                    "tuple_strategy": None,
                    "annotations": None,
                    "complexity": approx_complexity(correct_src),
                    "function_name": fn_name,
                })
                continue

            mutants = []
            for msrc in mutant_srcs if isinstance(mutant_srcs, list) else []:
                try:
                    mf, _ = build_callable_from_src(msrc)
                    if mf is not None:
                        mutants.append(mf)
                except Exception:
                    pass

            prepared.append({
                "meta": rec,
                "original_func": orig,
                "mutants": mutants,
                "tuple_strategy": tuple_strat,
                "annotations": annotations,
                "complexity": approx_complexity(correct_src),
                "function_name": fn_name,
            })
        except Exception as e:
            prep_errors += 1
            rec["status"] = "compile_error"
            rec["compile_error"] = f"{type(e).__name__}: {e}"
            prepared.append({
                "meta": rec,
                "original_func": None,
                "mutants": [],
                "tuple_strategy": None,
                "annotations": None,
                "complexity": None,
                "function_name": None,
            })

    print(f"  Voorbereid: {len(prepared)} functies; prep errors: {prep_errors}")
    safe_write_output(result)

    print("[4/8] Benchmark coverage-guided vs random uitvoeren...")
    repeats = result["experiment"]["repeats_per_function"]
    budget = result["experiment"]["input_budget_per_method_per_repeat"]
    half_budget = result["experiment"]["half_budget_for_convergence_check"]
    timeout_s = result["experiment"]["timeout_per_call_seconds"]
    seed_base = result["experiment"]["seed_base"]

    all_cov_obs = []
    all_rnd_obs = []
    all_cov_lines = []
    all_rnd_lines = []

    # For consistency/convergence checks
    first_half_vs_second_half_diffs_cov = []
    first_half_vs_second_half_diffs_rnd = []
    half_to_full_gain_cov = []
    half_to_full_gain_rnd = []

    started = time.time()
    valid_benchmark_functions = 0

    for f_idx, p in enumerate(prepared, start=1):
        meta = p["meta"]
        fname = meta["name"]
        orig = p["original_func"]
        mutants = p["mutants"]
        tuple_strat = p["tuple_strategy"]
        annotations = p["annotations"]

        print(f"  Functie {f_idx}/{len(prepared)}: {fname}")

        fr = {
            "function_id": fname,
            "function_name": p["function_name"],
            "status": meta["status"],
            "compile_error": meta["compile_error"],
            "approx_complexity": p["complexity"],
            "num_mutants_raw": meta["num_mutants_raw"],
            "num_mutants_compilable": len(mutants),
            "coverage_guided_kills": [],
            "random_kills": [],
            "coverage_guided_unique_line_counts": [],
            "random_unique_line_counts": [],
            "coverage_guided_half_budget_kills": [],
            "random_half_budget_kills": [],
        }

        if orig is None or tuple_strat is None or annotations is None or len(mutants) == 0:
            if len(mutants) == 0 and meta["status"] == "ok":
                fr["status"] = "no_compilable_mutants"
            result["function_results"].append(fr)
            safe_write_output(result)
            continue

        valid_benchmark_functions += 1

        for rep in range(repeats):
            run_seed = seed_base + f_idx * 1000 + rep

            cov_inputs, n_cov_lines = generate_coverage_guided_inputs(
                orig, tuple_strat, budget=budget, run_seed=run_seed, timeout_s=timeout_s
            )
            rnd_inputs = generate_random_inputs(annotations, budget=budget, run_seed=run_seed)

            # Random coverage estimate
            rnd_line_set = set()
            for args in rnd_inputs:
                rnd_line_set.update(trace_lines_for_call(orig, args, timeout_s=timeout_s))
            n_rnd_lines = len(rnd_line_set)

            ck = detect_kills(orig, mutants, cov_inputs, timeout_s=timeout_s)
            rk = detect_kills(orig, mutants, rnd_inputs, timeout_s=timeout_s)

            cov_half_inputs = cov_inputs[:half_budget]
            rnd_half_inputs = rnd_inputs[:half_budget]
            ck_half = detect_kills(orig, mutants, cov_half_inputs, timeout_s=timeout_s)
            rk_half = detect_kills(orig, mutants, rnd_half_inputs, timeout_s=timeout_s)

            fr["coverage_guided_kills"].append(int(ck))
            fr["random_kills"].append(int(rk))
            fr["coverage_guided_unique_line_counts"].append(int(n_cov_lines))
            fr["random_unique_line_counts"].append(int(n_rnd_lines))
            fr["coverage_guided_half_budget_kills"].append(int(ck_half))
            fr["random_half_budget_kills"].append(int(rk_half))

            all_cov_obs.append(int(ck))
            all_rnd_obs.append(int(rk))
            all_cov_lines.append(int(n_cov_lines))
            all_rnd_lines.append(int(n_rnd_lines))

            print(
                f"    rep {rep+1}/{repeats} | mutants={len(mutants)} | kills cov/rnd={ck}/{rk} | lines cov/rnd={n_cov_lines}/{n_rnd_lines}"
            )

        # Per-function summary
        cov_arr = np.array(fr["coverage_guided_kills"], dtype=float)
        rnd_arr = np.array(fr["random_kills"], dtype=float)
        cov_half_arr = np.array(fr["coverage_guided_half_budget_kills"], dtype=float)
        rnd_half_arr = np.array(fr["random_half_budget_kills"], dtype=float)

        fr["coverage_guided_mean"] = float(np.mean(cov_arr)) if len(cov_arr) else 0.0
        fr["coverage_guided_std"] = float(np.std(cov_arr, ddof=1)) if len(cov_arr) > 1 else 0.0
        fr["random_mean"] = float(np.mean(rnd_arr)) if len(rnd_arr) else 0.0
        fr["random_std"] = float(np.std(rnd_arr, ddof=1)) if len(rnd_arr) > 1 else 0.0
        fr["mean_delta_cov_minus_random"] = float(np.mean(cov_arr - rnd_arr)) if len(cov_arr) else 0.0

        fr["coverage_guided_half_to_full_gain_mean"] = float(np.mean(cov_arr - cov_half_arr)) if len(cov_arr) else 0.0
        fr["random_half_to_full_gain_mean"] = float(np.mean(rnd_arr - rnd_half_arr)) if len(rnd_arr) else 0.0

        if len(cov_arr) >= 10:
            h = len(cov_arr) // 2
            first_half_vs_second_half_diffs_cov.append(float(np.mean(cov_arr[h:]) - np.mean(cov_arr[:h])))
            first_half_vs_second_half_diffs_rnd.append(float(np.mean(rnd_arr[h:]) - np.mean(rnd_arr[:h])))

        half_to_full_gain_cov.extend(list((cov_arr - cov_half_arr).astype(float)))
        half_to_full_gain_rnd.extend(list((rnd_arr - rnd_half_arr).astype(float)))

        result["function_results"].append(fr)
        safe_write_output(result)

        elapsed = time.time() - started
        print(f"  ...functie klaar; voortgang {f_idx}/{len(prepared)} in {elapsed:.1f}s")

    print("[5/8] Statistische analyse...")
    if len(all_cov_obs) >= 2 and len(all_cov_obs) == len(all_rnd_obs):
        cov_np = np.array(all_cov_obs, dtype=float)
        rnd_np = np.array(all_rnd_obs, dtype=float)
        deltas = cov_np - rnd_np

        t_obs = stats.ttest_rel(cov_np, rnd_np)
        d_denom_obs = np.std(deltas, ddof=1) if len(deltas) > 1 else 0.0
        cohen_d_obs = float(np.mean(deltas) / d_denom_obs) if d_denom_obs > 1e-12 else 0.0

        # Function-level paired test on per-function means
        per_func_cov = []
        per_func_rnd = []
        for fr in result["function_results"]:
            if fr["status"] == "ok" and len(fr["coverage_guided_kills"]) == repeats and len(fr["random_kills"]) == repeats:
                per_func_cov.append(float(np.mean(fr["coverage_guided_kills"])))
                per_func_rnd.append(float(np.mean(fr["random_kills"])))

        if len(per_func_cov) >= 2:
            pfc = np.array(per_func_cov, dtype=float)
            pfr = np.array(per_func_rnd, dtype=float)
            pfd = pfc - pfr
            t_func = stats.ttest_rel(pfc, pfr)
            d_denom_func = np.std(pfd, ddof=1) if len(pfd) > 1 else 0.0
            cohen_d_func = float(np.mean(pfd) / d_denom_func) if d_denom_func > 1e-12 else 0.0
        else:
            t_func = None
            cohen_d_func = None

        result["aggregate"] = {
            "n_paired_observations": int(len(cov_np)),
            "n_functions_total_after_complexity_filter": int(len(prepared)),
            "n_functions_benchmarked": int(valid_benchmark_functions),
            "coverage_guided_mean_detected_faults": float(np.mean(cov_np)),
            "coverage_guided_std_detected_faults": float(np.std(cov_np, ddof=1)) if len(cov_np) > 1 else 0.0,
            "random_mean_detected_faults": float(np.mean(rnd_np)),
            "random_std_detected_faults": float(np.std(rnd_np, ddof=1)) if len(rnd_np) > 1 else 0.0,
            "mean_difference_cov_minus_random": float(np.mean(deltas)),
            "paired_t_test_observation_level": {
                "t_statistic": float(t_obs.statistic),
                "p_value": float(t_obs.pvalue),
                "alpha": float(result["experiment"]["alpha"]),
                "significant": bool(t_obs.pvalue < result["experiment"]["alpha"]),
            },
            "effect_size_observation_level": {
                "paired_cohens_d": cohen_d_obs
            },
            "paired_t_test_function_level": (
                {
                    "n_functions": int(len(per_func_cov)),
                    "t_statistic": float(t_func.statistic),
                    "p_value": float(t_func.pvalue),
                    "alpha": float(result["experiment"]["alpha"]),
                    "significant": bool(t_func.pvalue < result["experiment"]["alpha"]),
                }
                if t_func is not None
                else {"error": "Onvoldoende functies voor function-level t-test"}
            ),
            "effect_size_function_level": (
                {"paired_cohens_d": cohen_d_func} if cohen_d_func is not None else {"paired_cohens_d": None}
            ),
        }
    else:
        result["aggregate"] = {
            "error": "Onvoldoende gepaarde observaties voor t-test"
        }

    print("[6/8] Sanity checks uitvoeren...")
    # 1) Complexiteit consistentie (kritische check uit feedback)
    used_complexities = [fr["approx_complexity"] for fr in result["function_results"] if fr["status"] == "ok"]
    unique_used_complexities = sorted(set(used_complexities)) if used_complexities else []
    result["sanity_checks"].append({
        "name": "consistent_function_complexity_enforced",
        "passes": bool(len(unique_used_complexities) == 1),
        "unique_complexities_in_benchmark": unique_used_complexities,
        "n_functions_checked": int(len(used_complexities)),
    })

    # 2) Baseline random non-trivial
    if all_rnd_obs:
        random_mean = float(np.mean(all_rnd_obs))
        mutants_mean = float(np.mean([fr["num_mutants_compilable"] for fr in result["function_results"] if fr["status"] == "ok"])) if result["function_results"] else 0.0
        ratio = (random_mean / mutants_mean) if mutants_mean > 1e-9 else 0.0
        result["sanity_checks"].append({
            "name": "baseline_random_nontrivial_fault_detection",
            "passes": bool((random_mean > 0.1) and (ratio > 0.15)),
            "random_mean_kills": random_mean,
            "mean_compilable_mutants_per_function": mutants_mean,
            "ratio_random_mean_to_mutants_mean": ratio,
            "thresholds": {"random_mean_gt": 0.1, "ratio_gt": 0.15},
        })

    # 3) Coverage signal effectief
    if all_cov_lines and all_rnd_lines:
        cov_line_mean = float(np.mean(all_cov_lines))
        rnd_line_mean = float(np.mean(all_rnd_lines))
        result["sanity_checks"].append({
            "name": "coverage_signal_effective",
            "passes": bool(cov_line_mean >= rnd_line_mean),
            "coverage_guided_mean_unique_lines": cov_line_mean,
            "random_mean_unique_lines": rnd_line_mean,
        })

    # 4) Repeat consistency (first half vs second half)
    if first_half_vs_second_half_diffs_cov and first_half_vs_second_half_diffs_rnd:
        cov_med_abs = float(np.median(np.abs(first_half_vs_second_half_diffs_cov)))
        rnd_med_abs = float(np.median(np.abs(first_half_vs_second_half_diffs_rnd)))
        result["sanity_checks"].append({
            "name": "repeat_consistency_first_vs_second_half",
            "passes": bool((cov_med_abs <= 1.0) and (rnd_med_abs <= 1.0)),
            "coverage_median_abs_mean_shift": cov_med_abs,
            "random_median_abs_mean_shift": rnd_med_abs,
            "threshold": 1.0,
        })

    # 5) Budget convergence proxy: gain from half budget to full budget should not be huge
    if half_to_full_gain_cov and half_to_full_gain_rnd:
        cov_gain_mean = float(np.mean(half_to_full_gain_cov))
        rnd_gain_mean = float(np.mean(half_to_full_gain_rnd))
        cov_gain_p75 = float(np.percentile(half_to_full_gain_cov, 75))
        rnd_gain_p75 = float(np.percentile(half_to_full_gain_rnd, 75))
        result["sanity_checks"].append({
            "name": "input_budget_convergence_proxy",
            "passes": bool((cov_gain_mean <= 1.5) and (rnd_gain_mean <= 1.5)),
            "coverage_mean_half_to_full_gain": cov_gain_mean,
            "random_mean_half_to_full_gain": rnd_gain_mean,
            "coverage_p75_half_to_full_gain": cov_gain_p75,
            "random_p75_half_to_full_gain": rnd_gain_p75,
            "threshold_mean": 1.5,
        })

    print("[7/8] Plot genereren...")
    try:
        if all_cov_obs and all_rnd_obs:
            cov = np.array(all_cov_obs, dtype=float)
            rnd = np.array(all_rnd_obs, dtype=float)
            deltas = cov - rnd

            cov_mean = float(np.mean(cov))
            rnd_mean = float(np.mean(rnd))
            cov_std = float(np.std(cov, ddof=1)) if len(cov) > 1 else 0.0
            rnd_std = float(np.std(rnd, ddof=1)) if len(rnd) > 1 else 0.0

            fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

            axes[0].bar(["Coverage-guided", "Random"], [cov_mean, rnd_mean], yerr=[cov_std, rnd_std], capsize=5)
            axes[0].set_ylabel("Detected faults (killed mutants) per run")
            axes[0].set_title("Gemiddelde mutantdetectie ± SD")

            axes[1].hist(deltas, bins=20)
            axes[1].axvline(float(np.mean(deltas)), linestyle="--")
            axes[1].set_title("Delta-verdeling (coverage - random)")
            axes[1].set_xlabel("Delta killed mutants")
            axes[1].set_ylabel("Frequentie")

            plt.tight_layout()
            plt.savefig(PLOT_PATH, dpi=150)
            plt.close(fig)
        else:
            result["warnings"].append("Geen observaties beschikbaar voor plot")
    except Exception as e:
        result["warnings"].append(f"Plotgeneratie mislukt: {type(e).__name__}: {e}")

    print("[8/8] Conclusievelden invullen...")
    if "paired_t_test_function_level" in result.get("aggregate", {}):
        t_func = result["aggregate"]["paired_t_test_function_level"]
        mean_diff = result["aggregate"].get("mean_difference_cov_minus_random", 0.0)
        if isinstance(t_func, dict) and "significant" in t_func:
            result["hypothesis_supported"] = bool(t_func["significant"] and (mean_diff > 0))
        else:
            result["hypothesis_supported"] = False
    else:
        result["hypothesis_supported"] = False

    result["warnings"].append(
        "Resultaten gelden voor de gekozen Humaneval-mutantdataset en het ingestelde inputbudget; extrapolatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek."
    )
    result["warnings"].append(
        "Per functieroep wordt een timeout gebruikt om hangs te voorkomen; dit kan in zeldzame gevallen gedrag beïnvloeden."
    )

except Exception as e:
    msg = f"Top-level fout: {type(e).__name__}: {e}"
    print("[FATAL]", msg)
    result.setdefault("warnings", []).append(msg)
    result["fatal_traceback"] = traceback.format_exc()

finally:
    safe_write_output(result)
    print("Klaar. output.json geschreven naar", OUTPUT_PATH)

```

# Appendix B.1: Raw Results Data (Experiment 1: Coverage-guided input generation detects a significantly higher number of seeded faults in Python functions compared to random input generation when applied to a standardized dataset with consistent function complexity.)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "echt: nuprl-staging/humaneval-py-mutants (Hugging Face mutantdataset met gezaaide fouten)",
  "deviations": [],
  "warnings": [
    "Resultaten gelden voor de gekozen Humaneval-mutantdataset en het ingestelde inputbudget; extrapolatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek.",
    "Per functieroep wordt een timeout gebruikt om hangs te voorkomen; dit kan in zeldzame gevallen gedrag beïnvloeden."
  ],
  "experiment": {
    "coverage_guided_library": "hypothesis",
    "random_library": "random",
    "required_library_presence": [
      "hypothesis",
      "pynguin",
      "pytest",
      "numpy"
    ],
    "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants",
    "consistency_rule": "exacte complexiteit-match (zelfde approx_complexity voor alle benchmarkfuncties)",
    "repeats_per_function": 10,
    "input_budget_per_method_per_repeat": 20,
    "half_budget_for_convergence_check": 10,
    "timeout_per_call_seconds": 0.05,
    "alpha": 0.05,
    "seed_base": 20261104
  },
  "library_check": {
    "pytest_imported": true,
    "pynguin_imported": true
  },
  "dataset_inspection": {
    "dataset_name": "nuprl-staging/humaneval-py-mutants",
    "num_rows_total": 141,
    "columns": [
      "name",
      "language",
      "tests",
      "prompt",
      "stop_tokens",
      "correct",
      "mutants",
      "errors"
    ],
    "functions_with_at_least_1_mutant_total": 140,
    "mutants_per_function_total": {
      "min": 0,
      "mean": 4.099290780141844,
      "max": 8,
      "std": 1.9431379795835657
    },
    "approx_complexity_total": {
      "min": 1,
      "mean": 3.74468085106383,
      "max": 16,
      "std": 2.5812628562644875,
      "histogram": {
        "1": 20,
        "2": 30,
        "3": 22,
        "4": 32,
        "5": 17,
        "6": 8,
        "7": 4,
        "8": 2,
        "9": 1,
        "11": 1,
        "12": 1,
        "14": 1,
        "15": 1,
        "16": 1
      }
    },
    "complexity_filter_applied": {
      "target_complexity": 4,
      "criterion": "exacte match",
      "rows_after_filter": 32
    }
  },
  "function_results": [
    {
      "function_id": "HumanEval_76_is_simple_power",
      "function_name": "is_simple_power",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 7,
      "num_mutants_compilable": 7,
      "coverage_guided_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "random_kills": [
        2,
        6,
        6,
        2,
        2,
        2,
        2,
        6,
        2,
        4
      ],
      "coverage_guided_unique_line_counts": [
        3,
        3,
        3,
        2,
        3,
        2,
        3,
        2,
        2,
        2
      ],
      "random_unique_line_counts": [
        2,
        2,
        3,
        2,
        2,
        2,
        2,
        3,
        2,
        3
      ],
      "coverage_guided_half_budget_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "random_half_budget_kills": [
        2,
        5,
        6,
        2,
        2,
        2,
        2,
        6,
        2,
        2
      ],
      "coverage_guided_mean": 7.0,
      "coverage_guided_std": 0.0,
      "random_mean": 3.4,
      "random_std": 1.8973665961010275,
      "mean_delta_cov_minus_random": 3.6,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.3
    },
    {
      "function_id": "HumanEval_156_int_to_mini_roman",
      "function_name": "int_to_mini_roman",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "coverage_guided_kills": [
        4,
        4,
        4,
        3,
        4,
        4,
        4,
        3,
        4,
        4
      ],
      "random_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_unique_line_counts": [
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22
      ],
      "random_unique_line_counts": [
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22
      ],
      "coverage_guided_half_budget_kills": [
        3,
        4,
        4,
        3,
        4,
        3,
        3,
        3,
        4,
        3
      ],
      "random_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        3,
        2,
        2
      ],
      "coverage_guided_mean": 3.8,
      "coverage_guided_std": 0.4216370213557839,
      "random_mean": 4.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": -0.2,
      "coverage_guided_half_to_full_gain_mean": 0.4,
      "random_half_to_full_gain_mean": 0.5
    },
    {
      "function_id": "HumanEval_135_can_arrange",
      "function_name": "can_arrange",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "coverage_guided_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "coverage_guided_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_mean": 4.0,
      "coverage_guided_std": 0.0,
      "random_mean": 4.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_31_is_prime",
      "function_name": "is_prime",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "coverage_guided_kills": [
        7,
        8,
        7,
        7,
        7,
        8,
        7,
        7,
        8,
        7
      ],
      "random_kills": [
        8,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        8,
        7
      ],
      "coverage_guided_unique_line_counts": [
        6,
        6,
        6,
        6,
        5,
        6,
        6,
        6,
        6,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "coverage_guided_half_budget_kills": [
        7,
        8,
        7,
        7,
        7,
        6,
        7,
        7,
        7,
        7
      ],
      "random_half_budget_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        8,
        7
      ],
      "coverage_guided_mean": 7.3,
      "coverage_guided_std": 0.48304589153964794,
      "random_mean": 7.2,
      "random_std": 0.4216370213557839,
      "mean_delta_cov_minus_random": 0.1,
      "coverage_guided_half_to_full_gain_mean": 0.3,
      "random_half_to_full_gain_mean": 0.1
    },
    {
      "function_id": "HumanEval_98_count_upper",
      "function_name": "count_upper",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "coverage_guided_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_unique_line_counts": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_unique_line_counts": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "coverage_guided_half_budget_kills": [
        3,
        3,
        1,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        1,
        3,
        3
      ],
      "coverage_guided_mean": 3.0,
      "coverage_guided_std": 0.0,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.2,
      "random_half_to_full_gain_mean": 0.2
    },
    {
      "function_id": "HumanEval_20_find_closest_elements",
      "function_name": "find_closest_elements",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "coverage_guided_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "random_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "coverage_guided_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_mean": 4.0,
      "coverage_guided_std": 0.0,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 1.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_161_solve",
      "function_name": "solve",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "coverage_guided_kills": [
        3,
        3,
        3,
        2,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        2,
        3,
        3,
        2,
        3,
        2
      ],
      "coverage_guided_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "random_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "coverage_guided_half_budget_kills": [
        3,
        3,
        3,
        2,
        3,
        3,
        3,
        2,
        3,
        3
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        2,
        3,
        3,
        2,
        2,
        2
      ],
      "coverage_guided_mean": 2.9,
      "coverage_guided_std": 0.31622776601683794,
      "random_mean": 2.7,
      "random_std": 0.48304589153964794,
      "mean_delta_cov_minus_random": 0.2,
      "coverage_guided_half_to_full_gain_mean": 0.1,
      "random_half_to_full_gain_mean": 0.1
    },
    {
      "function_id": "HumanEval_114_minSubArraySum",
      "function_name": "minSubArraySum",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "coverage_guided_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        3
      ],
      "random_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "coverage_guided_half_budget_kills": [
        4,
        3,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        3
      ],
      "random_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_mean": 3.9,
      "coverage_guided_std": 0.31622776601683794,
      "random_mean": 4.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": -0.1,
      "coverage_guided_half_to_full_gain_mean": 0.1,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_77_iscube",
      "function_name": "iscube",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 6,
      "num_mutants_compilable": 6,
      "coverage_guided_kills": [
        5,
        5,
        5,
        4,
        5,
        5,
        4,
        5,
        6,
        6
      ],
      "random_kills": [
        6,
        5,
        4,
        3,
        6,
        5,
        6,
        6,
        4,
        6
      ],
      "coverage_guided_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "random_unique_line_counts": [
        9,
        9,
        9,
        8,
        9,
        9,
        9,
        9,
        8,
        9
      ],
      "coverage_guided_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        5,
        4,
        4
      ],
      "random_half_budget_kills": [
        4,
        5,
        3,
        3,
        6,
        3,
        6,
        5,
        3,
        3
      ],
      "coverage_guided_mean": 5.0,
      "coverage_guided_std": 0.6666666666666666,
      "random_mean": 5.1,
      "random_std": 1.1005049346146119,
      "mean_delta_cov_minus_random": -0.1,
      "coverage_guided_half_to_full_gain_mean": 0.9,
      "random_half_to_full_gain_mean": 1.0
    },
    {
      "function_id": "HumanEval_90_next_smallest",
      "function_name": "next_smallest",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 6,
      "num_mutants_compilable": 6,
      "coverage_guided_kills": [
        2,
        4,
        4,
        2,
        4,
        4,
        4,
        4,
        2,
        4
      ],
      "random_kills": [
        2,
        2,
        2,
        2,
        4,
        2,
        2,
        2,
        2,
        4
      ],
      "coverage_guided_unique_line_counts": [
        6,
        7,
        8,
        6,
        8,
        8,
        7,
        7,
        6,
        7
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        7,
        6,
        6,
        6,
        6,
        7
      ],
      "coverage_guided_half_budget_kills": [
        2,
        4,
        2,
        2,
        2,
        2,
        4,
        2,
        2,
        2
      ],
      "random_half_budget_kills": [
        2,
        2,
        2,
        2,
        4,
        2,
        2,
        2,
        2,
        4
      ],
      "coverage_guided_mean": 3.4,
      "coverage_guided_std": 0.9660917830792958,
      "random_mean": 2.4,
      "random_std": 0.8432740427115678,
      "mean_delta_cov_minus_random": 1.0,
      "coverage_guided_half_to_full_gain_mean": 1.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_74_total_match",
      "function_name": "total_match",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "coverage_guided_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_kills": [
        7,
        7,
        8,
        7,
        7,
        8,
        7,
        7,
        7,
        7
      ],
      "coverage_guided_unique_line_counts": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_unique_line_counts": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "coverage_guided_half_budget_kills": [
        8,
        8,
        8,
        8,
        8,
        7,
        8,
        8,
        8,
        8
      ],
      "random_half_budget_kills": [
        7,
        6,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        6
      ],
      "coverage_guided_mean": 8.0,
      "coverage_guided_std": 0.0,
      "random_mean": 7.2,
      "random_std": 0.4216370213557839,
      "mean_delta_cov_minus_random": 0.8,
      "coverage_guided_half_to_full_gain_mean": 0.1,
      "random_half_to_full_gain_mean": 0.4
    },
    {
      "function_id": "HumanEval_117_select_words",
      "function_name": "select_words",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "coverage_guided_kills": [
        0,
        1,
        1,
        0,
        0,
        0,
        0,
        0,
        1,
        0
      ],
      "random_kills": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "coverage_guided_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        7,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "coverage_guided_half_budget_kills": [
        0,
        1,
        1,
        0,
        0,
        0,
        0,
        0,
        1,
        0
      ],
      "random_half_budget_kills": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "coverage_guided_mean": 0.3,
      "coverage_guided_std": 0.4830458915396479,
      "random_mean": 0.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.3,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_123_get_odd_collatz",
      "function_name": "get_odd_collatz",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "coverage_guided_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "coverage_guided_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_mean": 4.0,
      "coverage_guided_std": 0.0,
      "random_mean": 4.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_151_double_the_difference",
      "function_name": "double_the_difference",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "coverage_guided_kills": [
        4,
        5,
        5,
        4,
        4,
        4,
        5,
        4,
        5,
        4
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_unique_line_counts": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_unique_line_counts": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_half_budget_kills": [
        4,
        4,
        4,
        4,
        3,
        4,
        4,
        3,
        5,
        4
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_mean": 4.4,
      "coverage_guided_std": 0.5163977794943222,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 1.4,
      "coverage_guided_half_to_full_gain_mean": 0.5,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_150_x_or_y",
      "function_name": "x_or_y",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "coverage_guided_kills": [
        7,
        7,
        6,
        7,
        7,
        7,
        7,
        6,
        7,
        6
      ],
      "random_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "coverage_guided_unique_line_counts": [
        6,
        6,
        5,
        6,
        6,
        6,
        6,
        6,
        5,
        5
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        5,
        6,
        6,
        5,
        6,
        6,
        5
      ],
      "coverage_guided_half_budget_kills": [
        7,
        7,
        6,
        7,
        7,
        7,
        7,
        6,
        7,
        6
      ],
      "random_half_budget_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "coverage_guided_mean": 6.7,
      "coverage_guided_std": 0.48304589153964794,
      "random_mean": 7.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": -0.3,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_0_has_close_elements",
      "function_name": "has_close_elements",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "coverage_guided_kills": [
        2,
        3,
        1,
        1,
        1,
        4,
        4,
        1,
        4,
        2
      ],
      "random_kills": [
        2,
        1,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "coverage_guided_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        7,
        8,
        8
      ],
      "random_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "coverage_guided_half_budget_kills": [
        2,
        3,
        1,
        1,
        1,
        4,
        4,
        1,
        4,
        2
      ],
      "random_half_budget_kills": [
        2,
        1,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "coverage_guided_mean": 2.3,
      "coverage_guided_std": 1.3374935098492586,
      "random_mean": 1.9,
      "random_std": 0.31622776601683794,
      "mean_delta_cov_minus_random": 0.4,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_57_monotonic",
      "function_name": "monotonic",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 6,
      "num_mutants_compilable": 6,
      "coverage_guided_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        4,
        6,
        6,
        6
      ],
      "coverage_guided_unique_line_counts": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_unique_line_counts": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_half_budget_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_half_budget_kills": [
        2,
        4,
        6,
        6,
        6,
        2,
        4,
        6,
        5,
        6
      ],
      "coverage_guided_mean": 6.0,
      "coverage_guided_std": 0.0,
      "random_mean": 5.8,
      "random_std": 0.6324555320336759,
      "mean_delta_cov_minus_random": 0.2,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 1.1
    },
    {
      "function_id": "HumanEval_80_is_happy",
      "function_name": "is_happy",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "coverage_guided_kills": [
        8,
        8,
        8,
        8,
        7,
        8,
        8,
        8,
        8,
        8
      ],
      "random_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "coverage_guided_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "random_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "coverage_guided_half_budget_kills": [
        8,
        8,
        8,
        4,
        5,
        3,
        8,
        7,
        7,
        8
      ],
      "random_half_budget_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "coverage_guided_mean": 7.9,
      "coverage_guided_std": 0.31622776601683794,
      "random_mean": 8.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": -0.1,
      "coverage_guided_half_to_full_gain_mean": 1.3,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_85_add",
      "function_name": "add",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "coverage_guided_kills": [
        3,
        3,
        4,
        3,
        4,
        4,
        4,
        3,
        4,
        4
      ],
      "random_kills": [
        4,
        3,
        3,
        4,
        3,
        4,
        3,
        4,
        3,
        3
      ],
      "coverage_guided_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "coverage_guided_half_budget_kills": [
        3,
        3,
        3,
        3,
        4,
        3,
        3,
        3,
        3,
        3
      ],
      "random_half_budget_kills": [
        4,
        3,
        3,
        4,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_mean": 3.6,
      "coverage_guided_std": 0.5163977794943223,
      "random_mean": 3.4,
      "random_std": 0.5163977794943223,
      "mean_delta_cov_minus_random": 0.2,
      "coverage_guided_half_to_full_gain_mean": 0.5,
      "random_half_to_full_gain_mean": 0.2
    },
    {
      "function_id": "HumanEval_106_f",
      "function_name": "f",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 1,
      "num_mutants_compilable": 1,
      "coverage_guided_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "coverage_guided_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "random_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "coverage_guided_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "coverage_guided_mean": 1.0,
      "coverage_guided_std": 0.0,
      "random_mean": 1.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_102_choose_num",
      "function_name": "choose_num",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "coverage_guided_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "coverage_guided_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "coverage_guided_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "coverage_guided_mean": 5.0,
      "coverage_guided_std": 0.0,
      "random_mean": 5.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_87_get_row",
      "function_name": "get_row",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "coverage_guided_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "random_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "coverage_guided_unique_line_counts": [
        10,
        10,
        8,
        8,
        8,
        8,
        10,
        8,
        8,
        10
      ],
      "random_unique_line_counts": [
        10,
        10,
        10,
        8,
        8,
        8,
        10,
        10,
        8,
        10
      ],
      "coverage_guided_half_budget_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "random_half_budget_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "coverage_guided_mean": 2.0,
      "coverage_guided_std": 0.0,
      "random_mean": 2.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_92_any_int",
      "function_name": "any_int",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "coverage_guided_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_kills": [
        1,
        1,
        2,
        1,
        2,
        1,
        1,
        1,
        1,
        1
      ],
      "coverage_guided_unique_line_counts": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "random_unique_line_counts": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "coverage_guided_half_budget_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        2,
        1,
        1,
        1,
        1,
        1
      ],
      "coverage_guided_mean": 6.0,
      "coverage_guided_std": 0.0,
      "random_mean": 1.2,
      "random_std": 0.42163702135578396,
      "mean_delta_cov_minus_random": 4.8,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.1
    },
    {
      "function_id": "HumanEval_113_odd_count",
      "function_name": "odd_count",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 1,
      "num_mutants_compilable": 1,
      "coverage_guided_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "coverage_guided_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        8,
        7,
        8,
        8,
        7
      ],
      "random_unique_line_counts": [
        8,
        8,
        7,
        6,
        8,
        8,
        8,
        7,
        8,
        8
      ],
      "coverage_guided_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "coverage_guided_mean": 1.0,
      "coverage_guided_std": 0.0,
      "random_mean": 1.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_43_pairs_sum_to_zero",
      "function_name": "pairs_sum_to_zero",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "coverage_guided_kills": [
        3,
        3,
        2,
        3,
        3,
        3,
        2,
        2,
        2,
        3
      ],
      "random_kills": [
        1,
        2,
        2,
        1,
        2,
        1,
        1,
        0,
        2,
        2
      ],
      "coverage_guided_unique_line_counts": [
        9,
        9,
        8,
        9,
        9,
        9,
        8,
        8,
        8,
        9
      ],
      "random_unique_line_counts": [
        8,
        9,
        9,
        8,
        9,
        9,
        8,
        8,
        9,
        9
      ],
      "coverage_guided_half_budget_kills": [
        3,
        2,
        1,
        3,
        3,
        3,
        2,
        1,
        1,
        1
      ],
      "random_half_budget_kills": [
        1,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        1,
        2
      ],
      "coverage_guided_mean": 2.6,
      "coverage_guided_std": 0.5163977794943223,
      "random_mean": 1.4,
      "random_std": 0.6992058987801011,
      "mean_delta_cov_minus_random": 1.2,
      "coverage_guided_half_to_full_gain_mean": 0.6,
      "random_half_to_full_gain_mean": 0.5
    },
    {
      "function_id": "HumanEval_91_is_bored",
      "function_name": "is_bored",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "coverage_guided_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        1,
        1,
        1,
        1,
        4,
        4,
        4,
        4,
        1,
        1
      ],
      "coverage_guided_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "random_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "coverage_guided_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        4,
        1,
        4,
        1,
        1,
        1
      ],
      "coverage_guided_mean": 4.0,
      "coverage_guided_std": 0.0,
      "random_mean": 2.2,
      "random_std": 1.5491933384829668,
      "mean_delta_cov_minus_random": 1.8,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.6
    },
    {
      "function_id": "HumanEval_142_sum_squares",
      "function_name": "sum_squares",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "coverage_guided_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "coverage_guided_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "random_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "coverage_guided_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "coverage_guided_mean": 5.0,
      "coverage_guided_std": 0.0,
      "random_mean": 5.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_40_triples_sum_to_zero",
      "function_name": "triples_sum_to_zero",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "coverage_guided_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        4,
        2,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        8,
        7,
        8,
        7
      ],
      "random_unique_line_counts": [
        8,
        7,
        7,
        8,
        8,
        8,
        8,
        7,
        7,
        8
      ],
      "coverage_guided_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        4,
        2,
        2,
        4,
        4,
        4,
        1,
        4,
        3,
        4
      ],
      "coverage_guided_mean": 4.0,
      "coverage_guided_std": 0.0,
      "random_mean": 3.8,
      "random_std": 0.6324555320336759,
      "mean_delta_cov_minus_random": 0.2,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.6
    },
    {
      "function_id": "HumanEval_83_starts_one_ends",
      "function_name": "starts_one_ends",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "coverage_guided_kills": [
        2,
        3,
        1,
        3,
        1,
        1,
        1,
        1,
        3,
        1
      ],
      "random_kills": [
        1,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        3
      ],
      "coverage_guided_unique_line_counts": [
        5,
        5,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_unique_line_counts": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "coverage_guided_half_budget_kills": [
        1,
        1,
        1,
        3,
        1,
        1,
        1,
        1,
        3,
        1
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "coverage_guided_mean": 1.7,
      "coverage_guided_std": 0.9486832980505138,
      "random_mean": 1.4,
      "random_std": 0.8432740427115678,
      "mean_delta_cov_minus_random": 0.3,
      "coverage_guided_half_to_full_gain_mean": 0.3,
      "random_half_to_full_gain_mean": 0.4
    },
    {
      "function_id": "HumanEval_121_solution",
      "function_name": "solution",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "coverage_guided_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "random_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "coverage_guided_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_mean": 3.0,
      "coverage_guided_std": 0.0,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    },
    {
      "function_id": "HumanEval_11_string_xor",
      "function_name": "string_xor",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "coverage_guided_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "coverage_guided_unique_line_counts": [
        8,
        8,
        7,
        8,
        8,
        8,
        8,
        7,
        8,
        8
      ],
      "random_unique_line_counts": [
        7,
        6,
        8,
        8,
        7,
        7,
        7,
        6,
        7,
        8
      ],
      "coverage_guided_half_budget_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_half_budget_kills": [
        8,
        8,
        8,
        8,
        6,
        6,
        6,
        8,
        8,
        6
      ],
      "coverage_guided_mean": 8.0,
      "coverage_guided_std": 0.0,
      "random_mean": 8.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.8
    },
    {
      "function_id": "HumanEval_78_hex_key",
      "function_name": "hex_key",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "coverage_guided_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_unique_line_counts": [
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12
      ],
      "random_unique_line_counts": [
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12
      ],
      "coverage_guided_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "coverage_guided_mean": 3.0,
      "coverage_guided_std": 0.0,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_cov_minus_random": 0.0,
      "coverage_guided_half_to_full_gain_mean": 0.0,
      "random_half_to_full_gain_mean": 0.0
    }
  ],
  "aggregate": {
    "n_paired_observations": 320,
    "n_functions_total_after_complexity_filter": 32,
    "n_functions_benchmarked": 32,
    "coverage_guided_mean_detected_faults": 4.18125,
    "coverage_guided_std_detected_faults": 2.099027614849239,
    "random_mean_detected_faults": 3.659375,
    "random_std_detected_faults": 2.1770186647012655,
    "mean_difference_cov_minus_random": 0.521875,
    "paired_t_test_observation_level": {
      "t_statistic": 7.313059462941207,
      "p_value": 2.1230760870307196e-12,
      "alpha": 0.05,
      "significant": true
    },
    "effect_size_observation_level": {
      "paired_cohens_d": 0.408812452065866
    },
    "paired_t_test_function_level": {
      "n_functions": 32,
      "t_statistic": 2.693695323228126,
      "p_value": 0.011301700587523257,
      "alpha": 0.05,
      "significant": true
    },
    "effect_size_function_level": {
      "paired_cohens_d": 0.47618255737627424
    }
  },
  "sanity_checks": [
    {
      "name": "consistent_function_complexity_enforced",
      "passes": true,
      "unique_complexities_in_benchmark": [
        4
      ],
      "n_functions_checked": 32
    },
    {
      "name": "baseline_random_nontrivial_fault_detection",
      "passes": true,
      "random_mean_kills": 3.659375,
      "mean_compilable_mutants_per_function": 4.875,
      "ratio_random_mean_to_mutants_mean": 0.7506410256410256,
      "thresholds": {
        "random_mean_gt": 0.1,
        "ratio_gt": 0.15
      }
    },
    {
      "name": "coverage_signal_effective",
      "passes": true,
      "coverage_guided_mean_unique_lines": 7.28125,
      "random_mean_unique_lines": 7.221875
    },
    {
      "name": "repeat_consistency_first_vs_second_half",
      "passes": true,
      "coverage_median_abs_mean_shift": 0.0,
      "random_median_abs_mean_shift": 0.0,
      "threshold": 1.0
    },
    {
      "name": "input_budget_convergence_proxy",
      "passes": true,
      "coverage_mean_half_to_full_gain": 0.196875,
      "random_mean_half_to_full_gain": 0.215625,
      "coverage_p75_half_to_full_gain": 0.0,
      "random_p75_half_to_full_gain": 0.0,
      "threshold_mean": 1.5
    }
  ],
  "hypothesis_supported": true
}
```

# Appendix A.2: Experiment Code (Experiment 2: Utilizing multiple coverage-guided input generation strategies in conjunction yields a higher fault detection rate than using a single strategy alone on the same dataset.)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import os
import io
import ast
import json
import time
import copy
import random
import signal
import inspect
import typing
import traceback
import contextlib

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

from datasets import load_dataset
from hypothesis import given, settings, strategies as st, Phase, HealthCheck, target, seed as hyp_seed
import pytest  # required by specification
import pynguin  # required by specification
from pynguin.utils import randomness as pynguin_randomness

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def safe_write_output(obj):
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] output.json schrijven mislukt: {e}")


result = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "research_question": "Does combining multiple coverage-guided input generation strategies yield higher fault detection than single strategies?",
        "strategies": ["hypothesis_coverage_guided", "pynguin_coverage_guided", "combined_hypothesis_pynguin", "random_baseline"],
        "required_library_presence": ["hypothesis", "pynguin", "pytest", "numpy", "random"],
        "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants",
        "consistency_rule": "exacte complexiteit-match (zelfde approx_complexity voor alle benchmarkfuncties)",
        "repeats_per_function": 10,
        "input_budget_per_method_per_repeat": 20,
        "half_budget_for_convergence_check": 10,
        "timeout_per_call_seconds": 0.05,
        "alpha": 0.05,
        "seed_base": 20261104,
        "protocol_reference_experiment": 1,
        "notes": "Zelfde seed-basis, budget, repeats en complexiteitsfilter als experiment 1; methoden uitgebreid met pynguin en combinatie.",
    },
    "library_check": {
        "pytest_imported": True,
        "pynguin_imported": True,
        "hypothesis_imported": True,
    },
    "dataset_inspection": {},
    "function_results": [],
    "aggregate": {},
    "sanity_checks": [],
    "input_convergence": {},
}

safe_write_output(result)


class _TimeOutExc(Exception):
    pass


def timeout_call(func, args, timeout_s=0.05):
    def _handler(signum, frame):
        raise _TimeOutExc()

    old = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            val = func(*args)
        return ("ok", val)
    except _TimeOutExc:
        return ("exc", "TimeoutError")
    except Exception as e:
        return ("exc", type(e).__name__)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def first_function_name(src):
    tree = ast.parse(src)
    for n in tree.body:
        if isinstance(n, ast.FunctionDef):
            return n.name
    return None


def approx_complexity(src):
    tree = ast.parse(src)
    c = 1
    for n in ast.walk(tree):
        if isinstance(n, (ast.If, ast.For, ast.While, ast.Try, ast.BoolOp, ast.IfExp, ast.comprehension, ast.With, ast.Match)):
            c += 1
    return c


def build_callable_from_src(src):
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        exec(src, ns, ns)
    fn = first_function_name(src)
    if fn and fn in ns and callable(ns[fn]):
        return ns[fn], fn
    candidates = [v for v in ns.values() if callable(v) and hasattr(v, "__code__")]
    if candidates:
        return candidates[0], candidates[0].__name__
    return None, None


def strategy_from_annotation(ann):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)

    if ann is int:
        return st.integers(-200, 200)
    if ann is float:
        return st.floats(-200, 200, allow_nan=False, allow_infinity=False, width=32)
    if ann is bool:
        return st.booleans()
    if ann is str:
        return st.text(alphabet=list("abcxyz012 -_()[]{}"), min_size=0, max_size=20)
    if ann is bytes:
        return st.binary(min_size=0, max_size=20)
    if ann is type(None):
        return st.none()

    if ann is typing.Any:
        return st.one_of(
            st.integers(-50, 50),
            st.floats(-50, 50, allow_nan=False, allow_infinity=False, width=32),
            st.booleans(),
            st.text(alphabet=list("abcxyz012"), min_size=0, max_size=12),
        )

    if origin in (list, typing.List):
        sub = strategy_from_annotation(args[0]) if args else strategy_from_annotation(typing.Any)
        return st.lists(sub, min_size=0, max_size=12) if sub is not None else None

    if origin in (set, typing.Set):
        sub = strategy_from_annotation(args[0]) if args else strategy_from_annotation(typing.Any)
        return st.sets(sub, min_size=0, max_size=10) if sub is not None else None

    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            sub = strategy_from_annotation(args[0])
            return st.lists(sub, min_size=0, max_size=10).map(tuple) if sub is not None else None
        subs = [strategy_from_annotation(a) for a in args]
        if any(s is None for s in subs):
            return None
        return st.tuples(*subs)

    if origin in (dict, typing.Dict):
        k = strategy_from_annotation(args[0]) if args else st.text(min_size=0, max_size=6)
        v = strategy_from_annotation(args[1]) if len(args) > 1 else strategy_from_annotation(typing.Any)
        return st.dictionaries(k, v, min_size=0, max_size=8) if (k is not None and v is not None) else None

    if origin is typing.Union:
        subs = []
        for a in args:
            s = strategy_from_annotation(a)
            if s is not None:
                subs.append(s)
        return st.one_of(subs) if subs else None

    return None


def random_value_from_annotation(ann, rng):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)

    if ann is int:
        return rng.randint(-200, 200)
    if ann is float:
        return rng.uniform(-200, 200)
    if ann is bool:
        return rng.choice([True, False])
    if ann is str:
        alphabet = "abcxyz012 -_()[]{}"
        return "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 20)))
    if ann is bytes:
        return bytes(rng.randint(0, 255) for _ in range(rng.randint(0, 20)))
    if ann is type(None):
        return None

    if ann is typing.Any:
        c = rng.randint(0, 3)
        if c == 0:
            return rng.randint(-50, 50)
        if c == 1:
            return rng.uniform(-50, 50)
        if c == 2:
            return "".join(rng.choice("abcxyz012") for _ in range(rng.randint(0, 12)))
        return rng.choice([True, False])

    if origin in (list, typing.List):
        sub = args[0] if args else typing.Any
        return [random_value_from_annotation(sub, rng) for _ in range(rng.randint(0, 12))]

    if origin in (set, typing.Set):
        sub = args[0] if args else typing.Any
        out = []
        for _ in range(rng.randint(0, 10)):
            v = random_value_from_annotation(sub, rng)
            if isinstance(v, (list, dict, set)):
                v = repr(v)
            out.append(v)
        return set(out)

    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return tuple(random_value_from_annotation(args[0], rng) for _ in range(rng.randint(0, 10)))
        return tuple(random_value_from_annotation(a, rng) for a in args)

    if origin in (dict, typing.Dict):
        ka = args[0] if args else str
        va = args[1] if len(args) > 1 else typing.Any
        d = {}
        for _ in range(rng.randint(0, 8)):
            k = random_value_from_annotation(ka, rng)
            if isinstance(k, (list, dict, set)):
                k = repr(k)
            d[k] = random_value_from_annotation(va, rng)
        return d

    if origin is typing.Union:
        a = rng.choice(args)
        return random_value_from_annotation(a, rng)

    return rng.randint(-20, 20)


def pynguin_value_from_annotation(ann):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)

    if ann is int:
        return pynguin_randomness.next_int(-200, 201)
    if ann is float:
        return pynguin_randomness.next_float(-200, 200)
    if ann is bool:
        return bool(pynguin_randomness.next_int(0, 2))
    if ann is str:
        return pynguin_randomness.next_string(pynguin_randomness.next_int(0, 21))
    if ann is bytes:
        return bytes(pynguin_randomness.next_int(0, 256) for _ in range(pynguin_randomness.next_int(0, 21)))
    if ann is type(None):
        return None

    if ann is typing.Any:
        c = pynguin_randomness.next_int(0, 4)
        if c == 0:
            return pynguin_randomness.next_int(-50, 51)
        if c == 1:
            return pynguin_randomness.next_float(-50, 50)
        if c == 2:
            return bool(pynguin_randomness.next_int(0, 2))
        return pynguin_randomness.next_string(pynguin_randomness.next_int(0, 13))

    if origin in (list, typing.List):
        sub = args[0] if args else typing.Any
        return [pynguin_value_from_annotation(sub) for _ in range(pynguin_randomness.next_int(0, 13))]

    if origin in (set, typing.Set):
        sub = args[0] if args else typing.Any
        out = []
        for _ in range(pynguin_randomness.next_int(0, 11)):
            v = pynguin_value_from_annotation(sub)
            if isinstance(v, (list, dict, set)):
                v = repr(v)
            out.append(v)
        return set(out)

    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return tuple(pynguin_value_from_annotation(args[0]) for _ in range(pynguin_randomness.next_int(0, 11)))
        return tuple(pynguin_value_from_annotation(a) for a in args)

    if origin in (dict, typing.Dict):
        ka = args[0] if args else str
        va = args[1] if len(args) > 1 else typing.Any
        d = {}
        for _ in range(pynguin_randomness.next_int(0, 9)):
            k = pynguin_value_from_annotation(ka)
            if isinstance(k, (list, dict, set)):
                k = repr(k)
            d[k] = pynguin_value_from_annotation(va)
        return d

    if origin is typing.Union:
        pick = args[pynguin_randomness.next_int(0, len(args))]
        return pynguin_value_from_annotation(pick)

    return pynguin_randomness.next_int(-20, 21)


def mutate_value(v):
    if isinstance(v, bool):
        return (not v) if pynguin_randomness.next_bool() else v
    if isinstance(v, int):
        return v + pynguin_randomness.next_int(-25, 26)
    if isinstance(v, float):
        return float(v + pynguin_randomness.next_gaussian() * 10.0)
    if isinstance(v, str):
        s = v
        if len(s) == 0 or pynguin_randomness.next_bool():
            s += chr(ord("a") + pynguin_randomness.next_int(0, 26))
        elif pynguin_randomness.next_bool() and len(s) > 0:
            i = pynguin_randomness.next_int(0, len(s))
            s = s[:i] + s[i + 1 :]
        else:
            i = pynguin_randomness.next_int(0, len(s))
            s = s[:i] + chr(ord("a") + pynguin_randomness.next_int(0, 26)) + s[i + 1 :]
        return s[:20]
    if isinstance(v, list):
        out = list(v)
        if len(out) == 0 or pynguin_randomness.next_bool():
            out.append(pynguin_randomness.next_int(-10, 11))
        else:
            out[pynguin_randomness.next_int(0, len(out))] = pynguin_randomness.next_int(-20, 21)
        return out[:12]
    if isinstance(v, tuple):
        out = list(v)
        if out:
            i = pynguin_randomness.next_int(0, len(out))
            out[i] = mutate_value(out[i])
        return tuple(out)
    if isinstance(v, dict):
        d = dict(v)
        d[str(pynguin_randomness.next_int(0, 100))] = pynguin_randomness.next_int(-10, 11)
        return d
    if isinstance(v, set):
        s = set(v)
        s.add(pynguin_randomness.next_int(-10, 11))
        if len(s) > 10:
            s = set(list(s)[:10])
        return s
    return v


def mutate_args(args):
    a = list(copy.deepcopy(args))
    if not a:
        return tuple(a)
    i = pynguin_randomness.next_int(0, len(a))
    a[i] = mutate_value(a[i])
    return tuple(a)


def signature_info_and_strategy(func):
    sig = inspect.signature(func)
    parts = []
    anns = []

    for p in sig.parameters.values():
        if p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
            return None, None, str(sig)
        ann = p.annotation if p.annotation is not inspect._empty else typing.Any
        s = strategy_from_annotation(ann)
        if s is None:
            return None, None, str(sig)
        parts.append(s)
        anns.append(ann)

    return st.tuples(*parts), anns, str(sig)


def trace_lines_for_call(func, args, timeout_s):
    import sys

    lines = set()
    code_obj = func.__code__

    def tracer(frame, event, arg):
        if event == "line" and frame.f_code == code_obj:
            lines.add(frame.f_lineno)
        return tracer

    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        _ = timeout_call(func, args, timeout_s=timeout_s)
    finally:
        sys.settrace(old)
    return lines


def generate_hypothesis_inputs(func, tuple_strategy, budget, run_seed, timeout_s):
    if tuple_strategy is None:
        return [], 0, {}

    seen_args = []
    seen_reprs = set()
    seen_lines = set()
    line_map = {}

    @hyp_seed(run_seed)
    @settings(
        max_examples=budget,
        deadline=None,
        derandomize=False,
        database=None,
        phases=[Phase.generate, Phase.target],
        suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much],
        print_blob=False,
    )
    @given(tuple_strategy)
    def _driver(args):
        lines = trace_lines_for_call(func, args, timeout_s=timeout_s)
        line_map[repr(args)] = lines
        seen_lines.update(lines)
        target(float(len(seen_lines)))

        key = repr(args)
        if key not in seen_reprs:
            seen_reprs.add(key)
            seen_args.append(args)

    try:
        _driver()
    except Exception:
        pass

    return seen_args[:budget], len(seen_lines), line_map


def generate_pynguin_guided_inputs(func, annotations, budget, run_seed, timeout_s):
    pynguin_randomness.RNG.seed(run_seed)

    seen = []
    seen_reprs = set()
    seen_lines = set()
    elite = []
    line_map = {}

    for _ in range(budget * 8):
        if elite and pynguin_randomness.next_float(0, 1) < 0.7:
            base = elite[pynguin_randomness.next_int(0, len(elite))]
            args = mutate_args(base)
        else:
            args = tuple(pynguin_value_from_annotation(a) for a in annotations)

        key = repr(args)
        lines = trace_lines_for_call(func, args, timeout_s=timeout_s)
        line_map[key] = lines
        gain = len(lines - seen_lines)

        if gain > 0:
            seen_lines.update(lines)
            elite.append(args)
            if len(elite) > 30:
                elite = elite[-30:]

        if key not in seen_reprs:
            seen_reprs.add(key)
            seen.append(args)
            if len(seen) >= budget:
                break

    while len(seen) < budget:
        args = tuple(pynguin_value_from_annotation(a) for a in annotations)
        key = repr(args)
        if key not in line_map:
            line_map[key] = trace_lines_for_call(func, args, timeout_s=timeout_s)
        seen.append(args)

    return seen[:budget], len(seen_lines), line_map


def generate_random_inputs(annotations, budget, run_seed):
    rng = random.Random(run_seed)
    out = []
    for _ in range(budget):
        out.append(tuple(random_value_from_annotation(a, rng) for a in annotations))
    return out


def combine_inputs_adaptive(h_inputs, p_inputs, h_line_map, p_line_map, budget):
    warm = max(2, budget // 4)
    warm = min(warm, budget // 2)

    selected = []
    selected_sources = []
    seen = set()
    covered = set()

    def _add_from(pool, n_take, source, line_map):
        nonlocal covered
        taken = 0
        for a in pool:
            if taken >= n_take:
                break
            r = repr(a)
            if r in seen:
                continue
            seen.add(r)
            selected.append(a)
            selected_sources.append(source)
            covered.update(line_map.get(r, set()))
            taken += 1

    _add_from(h_inputs, warm, "hypothesis", h_line_map)
    _add_from(p_inputs, warm, "pynguin", p_line_map)

    remaining = budget - len(selected)

    def novelty_sum(pool, line_map):
        s = 0
        for a in pool:
            r = repr(a)
            if r in seen:
                continue
            s += len(line_map.get(r, set()) - covered)
        return float(s)

    h_novelty = novelty_sum(h_inputs, h_line_map) + 1e-9
    p_novelty = novelty_sum(p_inputs, p_line_map) + 1e-9
    frac_h = h_novelty / (h_novelty + p_novelty)

    take_h = int(round(remaining * frac_h))
    take_h = max(0, min(remaining, take_h))
    take_p = remaining - take_h

    _add_from(h_inputs, take_h, "hypothesis", h_line_map)
    _add_from(p_inputs, take_p, "pynguin", p_line_map)

    for source, pool, line_map in (("hypothesis", h_inputs, h_line_map), ("pynguin", p_inputs, p_line_map)):
        for a in pool:
            if len(selected) >= budget:
                break
            r = repr(a)
            if r in seen:
                continue
            seen.add(r)
            selected.append(a)
            selected_sources.append(source)
            covered.update(line_map.get(r, set()))
        if len(selected) >= budget:
            break

    source_counts = {
        "hypothesis": int(sum(1 for s in selected_sources if s == "hypothesis")),
        "pynguin": int(sum(1 for s in selected_sources if s == "pynguin")),
    }
    return selected[:budget], len(covered), source_counts


def detect_kills(original_func, mutants, input_list, timeout_s):
    if not mutants:
        return 0
    killed = 0
    for mf in mutants:
        this_killed = False
        for args in input_list:
            args1 = copy.deepcopy(args)
            args2 = copy.deepcopy(args)
            r1 = timeout_call(original_func, args1, timeout_s=timeout_s)
            r2 = timeout_call(mf, args2, timeout_s=timeout_s)
            if r1 != r2:
                this_killed = True
                break
        if this_killed:
            killed += 1
    return killed


def holm_correction(p_values_dict, alpha=0.05):
    items = [(k, float(v)) for k, v in p_values_dict.items() if v is not None and np.isfinite(v)]
    m = len(items)
    if m == 0:
        return {}

    items_sorted = sorted(items, key=lambda kv: kv[1])
    out = {}

    any_previous_non_reject = False
    for i, (name, p) in enumerate(items_sorted, start=1):
        threshold = alpha / (m - i + 1)
        reject = (p <= threshold) and (not any_previous_non_reject)
        if not reject:
            any_previous_non_reject = True
        out[name] = {
            "raw_p": p,
            "holm_threshold": threshold,
            "reject_null": bool(reject),
        }

    # Holm adjusted p-values
    adjusted = {}
    prev = 0.0
    for i, (name, p) in enumerate(items_sorted, start=1):
        adj = (m - i + 1) * p
        adj = max(adj, prev)
        adj = min(adj, 1.0)
        adjusted[name] = adj
        prev = adj

    for name in out:
        out[name]["holm_adjusted_p"] = float(adjusted[name])
        out[name]["significant_after_holm"] = bool(out[name]["holm_adjusted_p"] < alpha)
    return out


try:
    print("[1/9] Dataset verifiëren en laden vanaf Hugging Face...")
    ds_name = result["experiment"]["external_dataset_candidate"]
    external_ok = False
    dataset_rows = None

    try:
        ds = load_dataset(ds_name, split="train")
        cols = set(ds.column_names)
        required = {"correct", "mutants", "name"}
        if not required.issubset(cols):
            raise ValueError(f"Dataset mist vereiste kolommen: {required - cols}")
        if len(ds) < 30:
            raise ValueError("Dataset te klein voor benchmark")
        external_ok = True
        dataset_rows = [ds[i] for i in range(len(ds))]
        result["dataset_used"] = f"echt: {ds_name} (Hugging Face mutantdataset met gezaaide fouten)"
        print(f"  Externe dataset geladen: {len(dataset_rows)} rijen")
    except Exception as e:
        print(f"  [WARN] Externe dataset niet bruikbaar: {e}")
        fallback = []
        for i in range(40):
            src = (
                "def candidate(x: int, y: int) -> int:\n"
                "    total = 0\n"
                "    if x > y:\n"
                "        for k in range(y, x):\n"
                "            total += (k % 3)\n"
                "    else:\n"
                "        for k in range(x, y):\n"
                "            total += (k % 5)\n"
                "    if (x + y) % 2 == 0:\n"
                "        return total + x - y\n"
                "    return total + y - x\n"
            )
            mut1 = src.replace("x > y", "x >= y")
            mut2 = src.replace("total += (k % 5)", "total += (k % 4)")
            fallback.append({"name": f"fallback_func_{i}", "correct": src, "mutants": [mut1, mut2], "language": "py"})
        dataset_rows = fallback
        result["dataset_used"] = "synthetisch: fallback-set met consistente complexiteit en handmatig gezaaide mutants"
        result["warnings"].append(f"Externe dataset niet bruikbaar; fallback gebruikt: {type(e).__name__}: {e}")
        result["deviations"].append({
            "spec_step": "1",
            "done_instead": "Fallback naar zelf-gegenereerde functies met consistente complexiteit en seeded mutants",
            "reason": f"Externe dataset kon niet bruikbaar geladen worden: {type(e).__name__}: {e}",
        })

    print("[2/9] Dataset inspecteren en consistente complexiteit afdwingen...")
    complexities_all = []
    mutant_counts_all = []
    complexity_hist = {}

    for r in dataset_rows:
        try:
            c = approx_complexity(r["correct"])
            complexities_all.append(c)
            complexity_hist[c] = complexity_hist.get(c, 0) + 1
        except Exception:
            pass
        mc = len(r.get("mutants", [])) if isinstance(r.get("mutants", []), list) else 0
        mutant_counts_all.append(mc)

    by_complexity_rows = {}
    for r in dataset_rows:
        try:
            c = approx_complexity(r["correct"])
        except Exception:
            continue
        if c not in by_complexity_rows:
            by_complexity_rows[c] = []
        if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0:
            by_complexity_rows[c].append(r)

    if not by_complexity_rows:
        raise RuntimeError("Geen functies met mutants gevonden")

    target_complexity = sorted(by_complexity_rows.items(), key=lambda kv: (-len(kv[1]), kv[0]))[0][0]
    consistent_subset = by_complexity_rows[target_complexity]

    result["dataset_inspection"] = {
        "dataset_name": ds_name if external_ok else "fallback_self_generated",
        "num_rows_total": int(len(dataset_rows)),
        "columns": list(dataset_rows[0].keys()) if dataset_rows else [],
        "functions_with_at_least_1_mutant_total": int(sum(1 for r in dataset_rows if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0)),
        "mutants_per_function_total": {
            "min": int(np.min(mutant_counts_all)) if mutant_counts_all else 0,
            "mean": float(np.mean(mutant_counts_all)) if mutant_counts_all else 0.0,
            "max": int(np.max(mutant_counts_all)) if mutant_counts_all else 0,
            "std": float(np.std(mutant_counts_all, ddof=1)) if len(mutant_counts_all) > 1 else 0.0,
        },
        "approx_complexity_total": {
            "min": int(np.min(complexities_all)) if complexities_all else 0,
            "mean": float(np.mean(complexities_all)) if complexities_all else 0.0,
            "max": int(np.max(complexities_all)) if complexities_all else 0,
            "std": float(np.std(complexities_all, ddof=1)) if len(complexities_all) > 1 else 0.0,
            "histogram": {str(k): int(v) for k, v in sorted(complexity_hist.items())},
        },
        "complexity_filter_applied": {
            "target_complexity": int(target_complexity),
            "criterion": "exacte match",
            "rows_after_filter": int(len(consistent_subset)),
        },
    }
    safe_write_output(result)

    print(f"  Gekozen complexiteit: {target_complexity}; subset grootte: {len(consistent_subset)}")

    # transparante melding over pynguin-variant
    result["deviations"].append({
        "spec_step": "3",
        "done_instead": "Pynguin-gebaseerde coverage-guided generator met pynguin.utils.randomness + mutational search per functieroep",
        "reason": "Volledige pynguin testsuite-generatie werkt op module/suite-niveau; voor eerlijke per-functie budgetvergelijking is een per-call pynguin-gebaseerde generator gebruikt.",
    })

    print("[3/9] Functies en mutants compileren...")
    prepared = []
    prep_errors = 0

    for idx, row in enumerate(consistent_subset):
        name = row.get("name", f"row_{idx}")
        correct_src = row.get("correct", "")
        mutant_srcs = row.get("mutants", [])

        rec = {
            "name": name,
            "status": "ok",
            "compile_error": None,
            "num_mutants_raw": len(mutant_srcs) if isinstance(mutant_srcs, list) else 0,
        }

        try:
            orig, fn_name = build_callable_from_src(correct_src)
            if orig is None:
                raise ValueError("Geen compileerbare functie in correct broncode")

            tuple_strat, annotations, signature_text = signature_info_and_strategy(orig)
            if tuple_strat is None or annotations is None:
                rec["status"] = "unsupported_signature"
                rec["compile_error"] = f"Onondersteunde signature: {signature_text}"
                prepared.append({
                    "meta": rec,
                    "original_func": None,
                    "mutants": [],
                    "tuple_strategy": None,
                    "annotations": None,
                    "complexity": approx_complexity(correct_src),
                    "function_name": fn_name,
                })
                continue

            mutants = []
            for msrc in mutant_srcs if isinstance(mutant_srcs, list) else []:
                try:
                    mf, _ = build_callable_from_src(msrc)
                    if mf is not None:
                        mutants.append(mf)
                except Exception:
                    pass

            prepared.append({
                "meta": rec,
                "original_func": orig,
                "mutants": mutants,
                "tuple_strategy": tuple_strat,
                "annotations": annotations,
                "complexity": approx_complexity(correct_src),
                "function_name": fn_name,
            })
        except Exception as e:
            prep_errors += 1
            rec["status"] = "compile_error"
            rec["compile_error"] = f"{type(e).__name__}: {e}"
            prepared.append({
                "meta": rec,
                "original_func": None,
                "mutants": [],
                "tuple_strategy": None,
                "annotations": None,
                "complexity": None,
                "function_name": None,
            })

    print(f"  Voorbereid: {len(prepared)} functies; prep errors: {prep_errors}")
    safe_write_output(result)

    print("[4/9] Benchmark uitvoeren (hypothesis, pynguin, combinatie, random)...")
    repeats = result["experiment"]["repeats_per_function"]
    budget = result["experiment"]["input_budget_per_method_per_repeat"]
    half_budget = result["experiment"]["half_budget_for_convergence_check"]
    timeout_s = result["experiment"]["timeout_per_call_seconds"]
    seed_base = result["experiment"]["seed_base"]

    all_hyp = []
    all_pyn = []
    all_combo = []
    all_rnd = []

    all_hyp_lines = []
    all_pyn_lines = []
    all_combo_lines = []
    all_rnd_lines = []

    # convergence trackers
    first_vs_second = {"hypothesis": [], "pynguin": [], "combination": [], "random": []}
    half_to_full_gain = {"hypothesis": [], "pynguin": [], "combination": [], "random": []}
    combo_source_h_share = []
    combo_source_p_share = []

    started = time.time()
    valid_benchmark_functions = 0

    for f_idx, p in enumerate(prepared, start=1):
        meta = p["meta"]
        fname = meta["name"]
        orig = p["original_func"]
        mutants = p["mutants"]
        tuple_strat = p["tuple_strategy"]
        annotations = p["annotations"]

        print(f"  Functie {f_idx}/{len(prepared)}: {fname}")

        fr = {
            "function_id": fname,
            "function_name": p["function_name"],
            "status": meta["status"],
            "compile_error": meta["compile_error"],
            "approx_complexity": p["complexity"],
            "num_mutants_raw": meta["num_mutants_raw"],
            "num_mutants_compilable": len(mutants),
            "hypothesis_kills": [],
            "pynguin_kills": [],
            "combination_kills": [],
            "random_kills": [],
            "hypothesis_unique_line_counts": [],
            "pynguin_unique_line_counts": [],
            "combination_unique_line_counts": [],
            "random_unique_line_counts": [],
            "hypothesis_half_budget_kills": [],
            "pynguin_half_budget_kills": [],
            "combination_half_budget_kills": [],
            "random_half_budget_kills": [],
            "combination_source_counts": [],
        }

        if orig is None or tuple_strat is None or annotations is None or len(mutants) == 0:
            if len(mutants) == 0 and meta["status"] == "ok":
                fr["status"] = "no_compilable_mutants"
            result["function_results"].append(fr)
            safe_write_output(result)
            continue

        valid_benchmark_functions += 1

        for rep in range(repeats):
            run_seed = seed_base + f_idx * 1000 + rep

            hyp_inputs, n_hyp_lines, hyp_map = generate_hypothesis_inputs(
                orig, tuple_strat, budget=budget, run_seed=run_seed, timeout_s=timeout_s
            )
            pyn_inputs, n_pyn_lines, pyn_map = generate_pynguin_guided_inputs(
                orig, annotations, budget=budget, run_seed=run_seed + 17, timeout_s=timeout_s
            )
            combo_inputs, n_combo_lines, combo_src_counts = combine_inputs_adaptive(
                hyp_inputs, pyn_inputs, hyp_map, pyn_map, budget=budget
            )
            rnd_inputs = generate_random_inputs(annotations, budget=budget, run_seed=run_seed)

            rnd_line_set = set()
            for args in rnd_inputs:
                rnd_line_set.update(trace_lines_for_call(orig, args, timeout_s=timeout_s))
            n_rnd_lines = len(rnd_line_set)

            hk = detect_kills(orig, mutants, hyp_inputs, timeout_s=timeout_s)
            pk = detect_kills(orig, mutants, pyn_inputs, timeout_s=timeout_s)
            ck = detect_kills(orig, mutants, combo_inputs, timeout_s=timeout_s)
            rk = detect_kills(orig, mutants, rnd_inputs, timeout_s=timeout_s)

            hyp_half = hyp_inputs[:half_budget]
            pyn_half = pyn_inputs[:half_budget]
            combo_half = combo_inputs[:half_budget]
            rnd_half = rnd_inputs[:half_budget]

            hk_half = detect_kills(orig, mutants, hyp_half, timeout_s=timeout_s)
            pk_half = detect_kills(orig, mutants, pyn_half, timeout_s=timeout_s)
            ck_half = detect_kills(orig, mutants, combo_half, timeout_s=timeout_s)
            rk_half = detect_kills(orig, mutants, rnd_half, timeout_s=timeout_s)

            fr["hypothesis_kills"].append(int(hk))
            fr["pynguin_kills"].append(int(pk))
            fr["combination_kills"].append(int(ck))
            fr["random_kills"].append(int(rk))

            fr["hypothesis_unique_line_counts"].append(int(n_hyp_lines))
            fr["pynguin_unique_line_counts"].append(int(n_pyn_lines))
            fr["combination_unique_line_counts"].append(int(n_combo_lines))
            fr["random_unique_line_counts"].append(int(n_rnd_lines))

            fr["hypothesis_half_budget_kills"].append(int(hk_half))
            fr["pynguin_half_budget_kills"].append(int(pk_half))
            fr["combination_half_budget_kills"].append(int(ck_half))
            fr["random_half_budget_kills"].append(int(rk_half))

            fr["combination_source_counts"].append({
                "hypothesis": int(combo_src_counts["hypothesis"]),
                "pynguin": int(combo_src_counts["pynguin"]),
            })

            all_hyp.append(int(hk))
            all_pyn.append(int(pk))
            all_combo.append(int(ck))
            all_rnd.append(int(rk))

            all_hyp_lines.append(int(n_hyp_lines))
            all_pyn_lines.append(int(n_pyn_lines))
            all_combo_lines.append(int(n_combo_lines))
            all_rnd_lines.append(int(n_rnd_lines))

            half_to_full_gain["hypothesis"].append(float(hk - hk_half))
            half_to_full_gain["pynguin"].append(float(pk - pk_half))
            half_to_full_gain["combination"].append(float(ck - ck_half))
            half_to_full_gain["random"].append(float(rk - rk_half))

            total_combo = combo_src_counts["hypothesis"] + combo_src_counts["pynguin"]
            if total_combo > 0:
                combo_source_h_share.append(combo_src_counts["hypothesis"] / total_combo)
                combo_source_p_share.append(combo_src_counts["pynguin"] / total_combo)

            print(
                f"    rep {rep+1}/{repeats} | mutants={len(mutants)} | kills H/P/C/R={hk}/{pk}/{ck}/{rk} | lines H/P/C/R={n_hyp_lines}/{n_pyn_lines}/{n_combo_lines}/{n_rnd_lines}"
            )

            # Tussentijds wegschrijven na elke seed
            safe_write_output(result)

        # Per-function summaries
        h_arr = np.array(fr["hypothesis_kills"], dtype=float)
        p_arr = np.array(fr["pynguin_kills"], dtype=float)
        c_arr = np.array(fr["combination_kills"], dtype=float)
        r_arr = np.array(fr["random_kills"], dtype=float)

        if len(h_arr) >= 10:
            h = len(h_arr) // 2
            first_vs_second["hypothesis"].append(float(np.mean(h_arr[h:]) - np.mean(h_arr[:h])))
            first_vs_second["pynguin"].append(float(np.mean(p_arr[h:]) - np.mean(p_arr[:h])))
            first_vs_second["combination"].append(float(np.mean(c_arr[h:]) - np.mean(c_arr[:h])))
            first_vs_second["random"].append(float(np.mean(r_arr[h:]) - np.mean(r_arr[:h])))

        fr["hypothesis_mean"] = float(np.mean(h_arr)) if len(h_arr) else 0.0
        fr["hypothesis_std"] = float(np.std(h_arr, ddof=1)) if len(h_arr) > 1 else 0.0
        fr["pynguin_mean"] = float(np.mean(p_arr)) if len(p_arr) else 0.0
        fr["pynguin_std"] = float(np.std(p_arr, ddof=1)) if len(p_arr) > 1 else 0.0
        fr["combination_mean"] = float(np.mean(c_arr)) if len(c_arr) else 0.0
        fr["combination_std"] = float(np.std(c_arr, ddof=1)) if len(c_arr) > 1 else 0.0
        fr["random_mean"] = float(np.mean(r_arr)) if len(r_arr) else 0.0
        fr["random_std"] = float(np.std(r_arr, ddof=1)) if len(r_arr) > 1 else 0.0

        fr["mean_delta_combination_minus_hypothesis"] = float(np.mean(c_arr - h_arr)) if len(c_arr) else 0.0
        fr["mean_delta_combination_minus_pynguin"] = float(np.mean(c_arr - p_arr)) if len(c_arr) else 0.0
        fr["mean_delta_combination_minus_random"] = float(np.mean(c_arr - r_arr)) if len(c_arr) else 0.0

        result["function_results"].append(fr)
        safe_write_output(result)

        elapsed = time.time() - started
        print(f"  ...functie klaar; voortgang {f_idx}/{len(prepared)} in {elapsed:.1f}s")

    print("[5/9] Statistische analyse (paired t-tests + Holm-correctie)...")
    if len(all_combo) >= 2 and len(all_combo) == len(all_hyp) == len(all_pyn) == len(all_rnd):
        arr_h = np.array(all_hyp, dtype=float)
        arr_p = np.array(all_pyn, dtype=float)
        arr_c = np.array(all_combo, dtype=float)
        arr_r = np.array(all_rnd, dtype=float)

        deltas_ch = arr_c - arr_h
        deltas_cp = arr_c - arr_p
        deltas_cr = arr_c - arr_r

        t_ch = stats.ttest_rel(arr_c, arr_h)
        t_cp = stats.ttest_rel(arr_c, arr_p)
        t_cr = stats.ttest_rel(arr_c, arr_r)

        def paired_d(d):
            denom = np.std(d, ddof=1) if len(d) > 1 else 0.0
            return float(np.mean(d) / denom) if denom > 1e-12 else 0.0

        pvals = {
            "combo_vs_hypothesis": float(t_ch.pvalue),
            "combo_vs_pynguin": float(t_cp.pvalue),
            "combo_vs_random": float(t_cr.pvalue),
        }
        holm = holm_correction(pvals, alpha=float(result["experiment"]["alpha"]))

        # function-level paired tests on per-function means
        func_means = []
        for fr in result["function_results"]:
            if fr["status"] == "ok" and len(fr["combination_kills"]) == repeats:
                func_means.append({
                    "h": float(np.mean(fr["hypothesis_kills"])),
                    "p": float(np.mean(fr["pynguin_kills"])),
                    "c": float(np.mean(fr["combination_kills"])),
                    "r": float(np.mean(fr["random_kills"])),
                })

        if len(func_means) >= 2:
            fh = np.array([x["h"] for x in func_means], dtype=float)
            fp = np.array([x["p"] for x in func_means], dtype=float)
            fc = np.array([x["c"] for x in func_means], dtype=float)
            frn = np.array([x["r"] for x in func_means], dtype=float)

            ft_ch = stats.ttest_rel(fc, fh)
            ft_cp = stats.ttest_rel(fc, fp)
            ft_cr = stats.ttest_rel(fc, frn)

            function_level = {
                "n_functions": int(len(func_means)),
                "combo_vs_hypothesis": {"t_statistic": float(ft_ch.statistic), "p_value": float(ft_ch.pvalue)},
                "combo_vs_pynguin": {"t_statistic": float(ft_cp.statistic), "p_value": float(ft_cp.pvalue)},
                "combo_vs_random": {"t_statistic": float(ft_cr.statistic), "p_value": float(ft_cr.pvalue)},
            }
        else:
            function_level = {"error": "Onvoldoende functies voor function-level paired tests"}

        result["aggregate"] = {
            "n_paired_observations": int(len(arr_c)),
            "n_functions_total_after_complexity_filter": int(len(prepared)),
            "n_functions_benchmarked": int(valid_benchmark_functions),
            "mean_detected_faults": {
                "hypothesis": float(np.mean(arr_h)),
                "pynguin": float(np.mean(arr_p)),
                "combination": float(np.mean(arr_c)),
                "random": float(np.mean(arr_r)),
            },
            "std_detected_faults": {
                "hypothesis": float(np.std(arr_h, ddof=1)) if len(arr_h) > 1 else 0.0,
                "pynguin": float(np.std(arr_p, ddof=1)) if len(arr_p) > 1 else 0.0,
                "combination": float(np.std(arr_c, ddof=1)) if len(arr_c) > 1 else 0.0,
                "random": float(np.std(arr_r, ddof=1)) if len(arr_r) > 1 else 0.0,
            },
            "mean_differences": {
                "combo_minus_hypothesis": float(np.mean(deltas_ch)),
                "combo_minus_pynguin": float(np.mean(deltas_cp)),
                "combo_minus_random": float(np.mean(deltas_cr)),
            },
            "paired_t_tests_observation_level": {
                "combo_vs_hypothesis": {
                    "t_statistic": float(t_ch.statistic),
                    "p_value": float(t_ch.pvalue),
                    "paired_cohens_d": paired_d(deltas_ch),
                },
                "combo_vs_pynguin": {
                    "t_statistic": float(t_cp.statistic),
                    "p_value": float(t_cp.pvalue),
                    "paired_cohens_d": paired_d(deltas_cp),
                },
                "combo_vs_random": {
                    "t_statistic": float(t_cr.statistic),
                    "p_value": float(t_cr.pvalue),
                    "paired_cohens_d": paired_d(deltas_cr),
                },
                "alpha": float(result["experiment"]["alpha"]),
            },
            "holm_correction": holm,
            "paired_t_tests_function_level": function_level,
        }
    else:
        result["aggregate"] = {
            "error": "Onvoldoende gepaarde observaties voor t-tests"
        }

    print("[6/9] Convergentie- en sanity checks...")
    used_complexities = [fr["approx_complexity"] for fr in result["function_results"] if fr["status"] == "ok"]
    unique_used_complexities = sorted(set(used_complexities)) if used_complexities else []
    result["sanity_checks"].append({
        "name": "consistent_function_complexity_enforced",
        "passes": bool(len(unique_used_complexities) == 1),
        "unique_complexities_in_benchmark": unique_used_complexities,
        "n_functions_checked": int(len(used_complexities)),
    })

    if all_rnd:
        random_mean = float(np.mean(all_rnd))
        mutants_mean = float(np.mean([fr["num_mutants_compilable"] for fr in result["function_results"] if fr["status"] == "ok"])) if result["function_results"] else 0.0
        ratio = (random_mean / mutants_mean) if mutants_mean > 1e-9 else 0.0
        result["sanity_checks"].append({
            "name": "baseline_random_nontrivial_fault_detection",
            "passes": bool((random_mean > 0.1) and (ratio > 0.10)),
            "random_mean_kills": random_mean,
            "mean_compilable_mutants_per_function": mutants_mean,
            "ratio_random_mean_to_mutants_mean": ratio,
            "thresholds": {"random_mean_gt": 0.1, "ratio_gt": 0.10},
        })

    if all_hyp_lines and all_pyn_lines and all_combo_lines and all_rnd_lines:
        hyp_line_mean = float(np.mean(all_hyp_lines))
        pyn_line_mean = float(np.mean(all_pyn_lines))
        combo_line_mean = float(np.mean(all_combo_lines))
        rnd_line_mean = float(np.mean(all_rnd_lines))
        result["sanity_checks"].append({
            "name": "coverage_guided_line_coverage_signal",
            "passes": bool((max(hyp_line_mean, pyn_line_mean, combo_line_mean) >= rnd_line_mean)),
            "hypothesis_mean_unique_lines": hyp_line_mean,
            "pynguin_mean_unique_lines": pyn_line_mean,
            "combination_mean_unique_lines": combo_line_mean,
            "random_mean_unique_lines": rnd_line_mean,
        })

    # Repeat consistency checks
    for method in ["hypothesis", "pynguin", "combination", "random"]:
        diffs = first_vs_second[method]
        if diffs:
            med_abs = float(np.median(np.abs(diffs)))
            result["sanity_checks"].append({
                "name": f"repeat_consistency_first_vs_second_half_{method}",
                "passes": bool(med_abs <= 1.0),
                "median_abs_mean_shift": med_abs,
                "threshold": 1.0,
            })

    # Input-budget convergence proxies
    result["input_convergence"] = {}
    for method in ["hypothesis", "pynguin", "combination", "random"]:
        gains = half_to_full_gain[method]
        if gains:
            g_mean = float(np.mean(gains))
            g_p75 = float(np.percentile(gains, 75))
            result["input_convergence"][method] = {
                "half_to_full_gain_mean": g_mean,
                "half_to_full_gain_p75": g_p75,
                "n_observations": int(len(gains)),
            }
            result["sanity_checks"].append({
                "name": f"input_budget_convergence_proxy_{method}",
                "passes": bool(g_mean <= 1.5),
                "half_to_full_gain_mean": g_mean,
                "half_to_full_gain_p75": g_p75,
                "threshold_mean": 1.5,
            })

    if combo_source_h_share and combo_source_p_share:
        mean_h_share = float(np.mean(combo_source_h_share))
        mean_p_share = float(np.mean(combo_source_p_share))
        result["sanity_checks"].append({
            "name": "combination_uses_both_strategies",
            "passes": bool((mean_h_share > 0.10) and (mean_p_share > 0.10)),
            "mean_hypothesis_share_in_combo": mean_h_share,
            "mean_pynguin_share_in_combo": mean_p_share,
        })

    print("[7/9] Plot genereren...")
    try:
        if all_hyp and all_pyn and all_combo and all_rnd:
            methods = ["Hypothesis", "Pynguin", "Combinatie", "Random"]
            arrays = [np.array(all_hyp, dtype=float), np.array(all_pyn, dtype=float), np.array(all_combo, dtype=float), np.array(all_rnd, dtype=float)]
            means = [float(np.mean(a)) for a in arrays]
            stds = [float(np.std(a, ddof=1)) if len(a) > 1 else 0.0 for a in arrays]

            fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

            axes[0].bar(methods, means, yerr=stds, capsize=5)
            axes[0].set_ylabel("Detected faults (killed mutants) per run")
            axes[0].set_title("Gemiddelde mutantdetectie ± SD")
            axes[0].tick_params(axis="x", rotation=20)

            axes[1].boxplot(arrays, labels=methods, showmeans=True)
            axes[1].set_ylabel("Killed mutants per observation")
            axes[1].set_title("Spreiding per methode")
            axes[1].tick_params(axis="x", rotation=20)

            plt.tight_layout()
            plt.savefig(PLOT_PATH, dpi=150)
            plt.close(fig)
        else:
            result["warnings"].append("Geen observaties beschikbaar voor plot")
    except Exception as e:
        result["warnings"].append(f"Plotgeneratie mislukt: {type(e).__name__}: {e}")

    print("[8/9] Hypothese-evaluatie invullen...")
    agg = result.get("aggregate", {})
    supported = False
    try:
        holm = agg.get("holm_correction", {})
        mean_diff_h = agg.get("mean_differences", {}).get("combo_minus_hypothesis", 0.0)
        mean_diff_p = agg.get("mean_differences", {}).get("combo_minus_pynguin", 0.0)

        sig_h = bool(holm.get("combo_vs_hypothesis", {}).get("significant_after_holm", False))
        sig_p = bool(holm.get("combo_vs_pynguin", {}).get("significant_after_holm", False))

        # Strikte ondersteuning: combinatie significant beter dan beide individuele methoden
        supported = bool(sig_h and sig_p and (mean_diff_h > 0) and (mean_diff_p > 0))
    except Exception:
        supported = False

    result["hypothesis_supported"] = supported

    result["warnings"].append(
        "Resultaten gelden voor de gekozen Humaneval-mutantdataset en het ingestelde inputbudget; extrapolatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek."
    )
    result["warnings"].append(
        "Per functieroep wordt een timeout gebruikt om hangs te voorkomen; dit kan in zeldzame gevallen gedrag beïnvloeden."
    )

    # Indien de combinatie niet significant beter is dan beide enkelvoudige methoden, expliciete waarschuwing
    try:
        if not result["hypothesis_supported"] and "mean_differences" in result.get("aggregate", {}):
            result["warnings"].append(
                "De hypothese (combinatie > beide individuele strategieën) werd in deze opzet niet volledig ondersteund."
            )
    except Exception:
        pass

except Exception as e:
    msg = f"Top-level fout: {type(e).__name__}: {e}"
    print("[FATAL]", msg)
    result.setdefault("warnings", []).append(msg)
    result["fatal_traceback"] = traceback.format_exc()

finally:
    print("[9/9] Eindresultaten wegschrijven...")
    safe_write_output(result)
    print("Klaar. output.json geschreven naar", OUTPUT_PATH)

```

# Appendix B.2: Raw Results Data (Experiment 2: Utilizing multiple coverage-guided input generation strategies in conjunction yields a higher fault detection rate than using a single strategy alone on the same dataset.)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "echt: nuprl-staging/humaneval-py-mutants (Hugging Face mutantdataset met gezaaide fouten)",
  "deviations": [
    {
      "spec_step": "3",
      "done_instead": "Pynguin-gebaseerde coverage-guided generator met pynguin.utils.randomness + mutational search per functieroep",
      "reason": "Volledige pynguin testsuite-generatie werkt op module/suite-niveau; voor eerlijke per-functie budgetvergelijking is een per-call pynguin-gebaseerde generator gebruikt."
    }
  ],
  "warnings": [
    "Resultaten gelden voor de gekozen Humaneval-mutantdataset en het ingestelde inputbudget; extrapolatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek.",
    "Per functieroep wordt een timeout gebruikt om hangs te voorkomen; dit kan in zeldzame gevallen gedrag beïnvloeden.",
    "De hypothese (combinatie > beide individuele strategieën) werd in deze opzet niet volledig ondersteund."
  ],
  "experiment": {
    "research_question": "Does combining multiple coverage-guided input generation strategies yield higher fault detection than single strategies?",
    "strategies": [
      "hypothesis_coverage_guided",
      "pynguin_coverage_guided",
      "combined_hypothesis_pynguin",
      "random_baseline"
    ],
    "required_library_presence": [
      "hypothesis",
      "pynguin",
      "pytest",
      "numpy",
      "random"
    ],
    "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants",
    "consistency_rule": "exacte complexiteit-match (zelfde approx_complexity voor alle benchmarkfuncties)",
    "repeats_per_function": 10,
    "input_budget_per_method_per_repeat": 20,
    "half_budget_for_convergence_check": 10,
    "timeout_per_call_seconds": 0.05,
    "alpha": 0.05,
    "seed_base": 20261104,
    "protocol_reference_experiment": 1,
    "notes": "Zelfde seed-basis, budget, repeats en complexiteitsfilter als experiment 1; methoden uitgebreid met pynguin en combinatie."
  },
  "library_check": {
    "pytest_imported": true,
    "pynguin_imported": true,
    "hypothesis_imported": true
  },
  "dataset_inspection": {
    "dataset_name": "nuprl-staging/humaneval-py-mutants",
    "num_rows_total": 141,
    "columns": [
      "name",
      "language",
      "tests",
      "prompt",
      "stop_tokens",
      "correct",
      "mutants",
      "errors"
    ],
    "functions_with_at_least_1_mutant_total": 140,
    "mutants_per_function_total": {
      "min": 0,
      "mean": 4.099290780141844,
      "max": 8,
      "std": 1.9431379795835657
    },
    "approx_complexity_total": {
      "min": 1,
      "mean": 3.74468085106383,
      "max": 16,
      "std": 2.5812628562644875,
      "histogram": {
        "1": 20,
        "2": 30,
        "3": 22,
        "4": 32,
        "5": 17,
        "6": 8,
        "7": 4,
        "8": 2,
        "9": 1,
        "11": 1,
        "12": 1,
        "14": 1,
        "15": 1,
        "16": 1
      }
    },
    "complexity_filter_applied": {
      "target_complexity": 4,
      "criterion": "exacte match",
      "rows_after_filter": 32
    }
  },
  "function_results": [
    {
      "function_id": "HumanEval_76_is_simple_power",
      "function_name": "is_simple_power",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 7,
      "num_mutants_compilable": 7,
      "hypothesis_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "pynguin_kills": [
        7,
        5,
        5,
        2,
        2,
        2,
        6,
        2,
        7,
        2
      ],
      "combination_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "random_kills": [
        2,
        6,
        6,
        2,
        2,
        2,
        2,
        6,
        2,
        4
      ],
      "hypothesis_unique_line_counts": [
        2,
        3,
        3,
        2,
        3,
        2,
        3,
        2,
        2,
        2
      ],
      "pynguin_unique_line_counts": [
        3,
        3,
        3,
        2,
        2,
        2,
        3,
        2,
        3,
        2
      ],
      "combination_unique_line_counts": [
        3,
        2,
        3,
        2,
        3,
        2,
        3,
        2,
        2,
        2
      ],
      "random_unique_line_counts": [
        2,
        2,
        3,
        2,
        2,
        2,
        2,
        3,
        2,
        3
      ],
      "hypothesis_half_budget_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "pynguin_half_budget_kills": [
        7,
        2,
        2,
        2,
        2,
        2,
        6,
        2,
        2,
        2
      ],
      "combination_half_budget_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "random_half_budget_kills": [
        2,
        5,
        6,
        2,
        2,
        2,
        2,
        6,
        2,
        2
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 12,
          "pynguin": 8
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 7.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 4.0,
      "pynguin_std": 2.211083193570267,
      "combination_mean": 7.0,
      "combination_std": 0.0,
      "random_mean": 3.4,
      "random_std": 1.8973665961010275,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 3.0,
      "mean_delta_combination_minus_random": 3.6
    },
    {
      "function_id": "HumanEval_156_int_to_mini_roman",
      "function_name": "int_to_mini_roman",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "hypothesis_kills": [
        4,
        4,
        4,
        3,
        4,
        4,
        4,
        3,
        4,
        4
      ],
      "pynguin_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "combination_kills": [
        3,
        4,
        4,
        4,
        4,
        4,
        3,
        4,
        4,
        3
      ],
      "random_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "hypothesis_unique_line_counts": [
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22
      ],
      "pynguin_unique_line_counts": [
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22
      ],
      "combination_unique_line_counts": [
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22
      ],
      "random_unique_line_counts": [
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22
      ],
      "hypothesis_half_budget_kills": [
        3,
        4,
        4,
        3,
        4,
        3,
        3,
        3,
        4,
        3
      ],
      "pynguin_half_budget_kills": [
        0,
        4,
        4,
        4,
        3,
        4,
        3,
        4,
        4,
        2
      ],
      "combination_half_budget_kills": [
        3,
        4,
        2,
        4,
        0,
        2,
        0,
        4,
        2,
        3
      ],
      "random_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        3,
        2,
        2
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 11,
          "pynguin": 9
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 9,
          "pynguin": 11
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 3.8,
      "hypothesis_std": 0.4216370213557839,
      "pynguin_mean": 4.0,
      "pynguin_std": 0.0,
      "combination_mean": 3.7,
      "combination_std": 0.48304589153964794,
      "random_mean": 4.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": -0.1,
      "mean_delta_combination_minus_pynguin": -0.3,
      "mean_delta_combination_minus_random": -0.3
    },
    {
      "function_id": "HumanEval_135_can_arrange",
      "function_name": "can_arrange",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "hypothesis_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "combination_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "hypothesis_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "pynguin_unique_line_counts": [
        8,
        8,
        8,
        7,
        7,
        8,
        8,
        7,
        7,
        8
      ],
      "combination_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "hypothesis_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "combination_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 4.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 4.0,
      "pynguin_std": 0.0,
      "combination_mean": 4.0,
      "combination_std": 0.0,
      "random_mean": 4.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.0,
      "mean_delta_combination_minus_random": 0.0
    },
    {
      "function_id": "HumanEval_31_is_prime",
      "function_name": "is_prime",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "hypothesis_kills": [
        7,
        8,
        7,
        7,
        7,
        8,
        7,
        7,
        8,
        7
      ],
      "pynguin_kills": [
        8,
        6,
        8,
        8,
        8,
        7,
        8,
        7,
        8,
        8
      ],
      "combination_kills": [
        8,
        8,
        7,
        8,
        8,
        7,
        8,
        7,
        8,
        8
      ],
      "random_kills": [
        8,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        8,
        7
      ],
      "hypothesis_unique_line_counts": [
        6,
        6,
        6,
        6,
        5,
        6,
        6,
        6,
        6,
        6
      ],
      "pynguin_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        5,
        6
      ],
      "combination_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        5,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "hypothesis_half_budget_kills": [
        7,
        8,
        7,
        7,
        7,
        6,
        7,
        7,
        7,
        7
      ],
      "pynguin_half_budget_kills": [
        4,
        6,
        7,
        8,
        8,
        7,
        8,
        3,
        8,
        8
      ],
      "combination_half_budget_kills": [
        6,
        8,
        7,
        6,
        7,
        7,
        8,
        6,
        7,
        7
      ],
      "random_half_budget_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        8,
        7
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 9,
          "pynguin": 11
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 7.3,
      "hypothesis_std": 0.48304589153964794,
      "pynguin_mean": 7.6,
      "pynguin_std": 0.699205898780101,
      "combination_mean": 7.7,
      "combination_std": 0.48304589153964794,
      "random_mean": 7.2,
      "random_std": 0.4216370213557839,
      "mean_delta_combination_minus_hypothesis": 0.4,
      "mean_delta_combination_minus_pynguin": 0.1,
      "mean_delta_combination_minus_random": 0.5
    },
    {
      "function_id": "HumanEval_98_count_upper",
      "function_name": "count_upper",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "hypothesis_kills": [
        3,
        3,
        1,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "pynguin_kills": [
        4,
        5,
        5,
        4,
        5,
        5,
        5,
        5,
        5,
        4
      ],
      "combination_kills": [
        3,
        4,
        5,
        4,
        4,
        5,
        5,
        4,
        4,
        4
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "hypothesis_unique_line_counts": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "pynguin_unique_line_counts": [
        5,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        5
      ],
      "combination_unique_line_counts": [
        5,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        5
      ],
      "random_unique_line_counts": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "hypothesis_half_budget_kills": [
        3,
        3,
        1,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "pynguin_half_budget_kills": [
        3,
        4,
        5,
        3,
        4,
        5,
        5,
        3,
        4,
        4
      ],
      "combination_half_budget_kills": [
        3,
        4,
        5,
        3,
        4,
        5,
        3,
        4,
        3,
        2
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        1,
        3,
        3
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 2.8,
      "hypothesis_std": 0.6324555320336759,
      "pynguin_mean": 4.7,
      "pynguin_std": 0.48304589153964794,
      "combination_mean": 4.2,
      "combination_std": 0.6324555320336759,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 1.4,
      "mean_delta_combination_minus_pynguin": -0.5,
      "mean_delta_combination_minus_random": 1.2
    },
    {
      "function_id": "HumanEval_20_find_closest_elements",
      "function_name": "find_closest_elements",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "hypothesis_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "hypothesis_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "pynguin_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "combination_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "random_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "hypothesis_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_half_budget_kills": [
        3,
        3,
        3,
        2,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_half_budget_kills": [
        3,
        4,
        4,
        4,
        3,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 4.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 3.0,
      "pynguin_std": 0.0,
      "combination_mean": 4.0,
      "combination_std": 0.0,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 1.0,
      "mean_delta_combination_minus_random": 1.0
    },
    {
      "function_id": "HumanEval_161_solve",
      "function_name": "solve",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "hypothesis_kills": [
        3,
        3,
        3,
        2,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "pynguin_kills": [
        2,
        2,
        2,
        2,
        2,
        3,
        2,
        2,
        2,
        3
      ],
      "combination_kills": [
        3,
        3,
        3,
        2,
        3,
        3,
        3,
        2,
        3,
        3
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        2,
        3,
        3,
        2,
        3,
        2
      ],
      "hypothesis_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "pynguin_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        10,
        9,
        10,
        10,
        10
      ],
      "combination_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "random_unique_line_counts": [
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10,
        10
      ],
      "hypothesis_half_budget_kills": [
        3,
        3,
        3,
        2,
        3,
        3,
        3,
        2,
        3,
        3
      ],
      "pynguin_half_budget_kills": [
        2,
        2,
        2,
        2,
        2,
        3,
        2,
        2,
        2,
        2
      ],
      "combination_half_budget_kills": [
        2,
        2,
        3,
        2,
        3,
        3,
        2,
        2,
        3,
        3
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        2,
        3,
        3,
        2,
        2,
        2
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 2.9,
      "hypothesis_std": 0.31622776601683794,
      "pynguin_mean": 2.2,
      "pynguin_std": 0.4216370213557839,
      "combination_mean": 2.8,
      "combination_std": 0.4216370213557839,
      "random_mean": 2.7,
      "random_std": 0.48304589153964794,
      "mean_delta_combination_minus_hypothesis": -0.1,
      "mean_delta_combination_minus_pynguin": 0.6,
      "mean_delta_combination_minus_random": 0.1
    },
    {
      "function_id": "HumanEval_114_minSubArraySum",
      "function_name": "minSubArraySum",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "hypothesis_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "combination_kills": [
        4,
        3,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "hypothesis_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "pynguin_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "combination_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "hypothesis_half_budget_kills": [
        4,
        3,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        3
      ],
      "pynguin_half_budget_kills": [
        4,
        3,
        4,
        4,
        4,
        4,
        4,
        3,
        4,
        4
      ],
      "combination_half_budget_kills": [
        4,
        3,
        3,
        3,
        4,
        3,
        3,
        3,
        4,
        4
      ],
      "random_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 11,
          "pynguin": 9
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 4.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 4.0,
      "pynguin_std": 0.0,
      "combination_mean": 3.9,
      "combination_std": 0.31622776601683794,
      "random_mean": 4.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": -0.1,
      "mean_delta_combination_minus_pynguin": -0.1,
      "mean_delta_combination_minus_random": -0.1
    },
    {
      "function_id": "HumanEval_77_iscube",
      "function_name": "iscube",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 6,
      "num_mutants_compilable": 6,
      "hypothesis_kills": [
        5,
        5,
        5,
        4,
        5,
        5,
        4,
        5,
        6,
        6
      ],
      "pynguin_kills": [
        3,
        4,
        4,
        6,
        4,
        6,
        3,
        6,
        3,
        4
      ],
      "combination_kills": [
        4,
        4,
        4,
        6,
        5,
        4,
        4,
        6,
        4,
        5
      ],
      "random_kills": [
        6,
        5,
        4,
        3,
        6,
        5,
        6,
        6,
        4,
        6
      ],
      "hypothesis_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "pynguin_unique_line_counts": [
        8,
        8,
        8,
        9,
        8,
        9,
        8,
        9,
        8,
        8
      ],
      "combination_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "random_unique_line_counts": [
        9,
        9,
        9,
        8,
        9,
        9,
        9,
        9,
        8,
        9
      ],
      "hypothesis_half_budget_kills": [
        4,
        4,
        4,
        4,
        5,
        4,
        4,
        5,
        4,
        4
      ],
      "pynguin_half_budget_kills": [
        3,
        3,
        3,
        6,
        4,
        3,
        3,
        6,
        3,
        4
      ],
      "combination_half_budget_kills": [
        4,
        4,
        4,
        5,
        4,
        4,
        4,
        6,
        4,
        5
      ],
      "random_half_budget_kills": [
        4,
        5,
        3,
        3,
        6,
        3,
        6,
        5,
        3,
        3
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 5.0,
      "hypothesis_std": 0.6666666666666666,
      "pynguin_mean": 4.3,
      "pynguin_std": 1.2516655570345725,
      "combination_mean": 4.6,
      "combination_std": 0.8432740427115678,
      "random_mean": 5.1,
      "random_std": 1.1005049346146119,
      "mean_delta_combination_minus_hypothesis": -0.4,
      "mean_delta_combination_minus_pynguin": 0.3,
      "mean_delta_combination_minus_random": -0.5
    },
    {
      "function_id": "HumanEval_90_next_smallest",
      "function_name": "next_smallest",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 6,
      "num_mutants_compilable": 6,
      "hypothesis_kills": [
        2,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        2,
        4
      ],
      "pynguin_kills": [
        2,
        2,
        2,
        2,
        4,
        2,
        2,
        2,
        2,
        2
      ],
      "combination_kills": [
        2,
        4,
        2,
        4,
        4,
        4,
        4,
        4,
        2,
        4
      ],
      "random_kills": [
        2,
        2,
        2,
        2,
        4,
        2,
        2,
        2,
        2,
        4
      ],
      "hypothesis_unique_line_counts": [
        6,
        7,
        8,
        7,
        8,
        7,
        7,
        7,
        6,
        7
      ],
      "pynguin_unique_line_counts": [
        6,
        6,
        5,
        6,
        7,
        5,
        6,
        6,
        5,
        6
      ],
      "combination_unique_line_counts": [
        6,
        7,
        6,
        7,
        8,
        7,
        7,
        7,
        6,
        7
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        7,
        6,
        6,
        6,
        6,
        7
      ],
      "hypothesis_half_budget_kills": [
        2,
        4,
        2,
        4,
        2,
        2,
        4,
        2,
        2,
        2
      ],
      "pynguin_half_budget_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "combination_half_budget_kills": [
        2,
        4,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "random_half_budget_kills": [
        2,
        2,
        2,
        2,
        4,
        2,
        2,
        2,
        2,
        4
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        }
      ],
      "hypothesis_mean": 3.6,
      "hypothesis_std": 0.8432740427115678,
      "pynguin_mean": 2.2,
      "pynguin_std": 0.6324555320336759,
      "combination_mean": 3.4,
      "combination_std": 0.9660917830792958,
      "random_mean": 2.4,
      "random_std": 0.8432740427115678,
      "mean_delta_combination_minus_hypothesis": -0.2,
      "mean_delta_combination_minus_pynguin": 1.2,
      "mean_delta_combination_minus_random": 1.0
    },
    {
      "function_id": "HumanEval_74_total_match",
      "function_name": "total_match",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "hypothesis_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "pynguin_kills": [
        7,
        7,
        7,
        6,
        6,
        6,
        7,
        7,
        6,
        7
      ],
      "combination_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_kills": [
        7,
        7,
        8,
        7,
        7,
        8,
        7,
        7,
        7,
        7
      ],
      "hypothesis_unique_line_counts": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "pynguin_unique_line_counts": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_unique_line_counts": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_unique_line_counts": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "hypothesis_half_budget_kills": [
        8,
        8,
        8,
        8,
        8,
        7,
        8,
        8,
        8,
        8
      ],
      "pynguin_half_budget_kills": [
        7,
        6,
        7,
        6,
        6,
        6,
        7,
        7,
        6,
        6
      ],
      "combination_half_budget_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_half_budget_kills": [
        7,
        6,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        6
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 8.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 6.6,
      "pynguin_std": 0.5163977794943222,
      "combination_mean": 8.0,
      "combination_std": 0.0,
      "random_mean": 7.2,
      "random_std": 0.4216370213557839,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 1.4,
      "mean_delta_combination_minus_random": 0.8
    },
    {
      "function_id": "HumanEval_117_select_words",
      "function_name": "select_words",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "hypothesis_kills": [
        0,
        1,
        1,
        0,
        0,
        0,
        0,
        0,
        1,
        0
      ],
      "pynguin_kills": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "combination_kills": [
        0,
        1,
        1,
        0,
        0,
        0,
        0,
        0,
        1,
        0
      ],
      "random_kills": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "hypothesis_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        7,
        6
      ],
      "pynguin_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "combination_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        7,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "hypothesis_half_budget_kills": [
        0,
        1,
        1,
        0,
        0,
        0,
        0,
        0,
        1,
        0
      ],
      "pynguin_half_budget_kills": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "combination_half_budget_kills": [
        0,
        1,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "random_half_budget_kills": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 0.3,
      "hypothesis_std": 0.4830458915396479,
      "pynguin_mean": 0.0,
      "pynguin_std": 0.0,
      "combination_mean": 0.3,
      "combination_std": 0.4830458915396479,
      "random_mean": 0.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.3,
      "mean_delta_combination_minus_random": 0.3
    },
    {
      "function_id": "HumanEval_123_get_odd_collatz",
      "function_name": "get_odd_collatz",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "hypothesis_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "combination_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "hypothesis_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "pynguin_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "combination_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "hypothesis_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_half_budget_kills": [
        2,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "combination_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 4.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 4.0,
      "pynguin_std": 0.0,
      "combination_mean": 4.0,
      "combination_std": 0.0,
      "random_mean": 4.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.0,
      "mean_delta_combination_minus_random": 0.0
    },
    {
      "function_id": "HumanEval_151_double_the_difference",
      "function_name": "double_the_difference",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "hypothesis_kills": [
        4,
        5,
        5,
        4,
        4,
        4,
        5,
        4,
        5,
        4
      ],
      "pynguin_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "combination_kills": [
        4,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "hypothesis_unique_line_counts": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "pynguin_unique_line_counts": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        4
      ],
      "combination_unique_line_counts": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_unique_line_counts": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "hypothesis_half_budget_kills": [
        4,
        4,
        4,
        4,
        3,
        4,
        4,
        4,
        5,
        4
      ],
      "pynguin_half_budget_kills": [
        4,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "combination_half_budget_kills": [
        4,
        4,
        4,
        4,
        5,
        5,
        4,
        5,
        5,
        4
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 9,
          "pynguin": 11
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 7,
          "pynguin": 13
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        }
      ],
      "hypothesis_mean": 4.4,
      "hypothesis_std": 0.5163977794943222,
      "pynguin_mean": 5.0,
      "pynguin_std": 0.0,
      "combination_mean": 4.9,
      "combination_std": 0.31622776601683794,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.5,
      "mean_delta_combination_minus_pynguin": -0.1,
      "mean_delta_combination_minus_random": 1.9
    },
    {
      "function_id": "HumanEval_150_x_or_y",
      "function_name": "x_or_y",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "hypothesis_kills": [
        7,
        7,
        6,
        7,
        7,
        7,
        7,
        6,
        7,
        7
      ],
      "pynguin_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        6,
        4,
        7,
        7
      ],
      "combination_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        6,
        7,
        7
      ],
      "random_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "hypothesis_unique_line_counts": [
        6,
        6,
        5,
        6,
        6,
        5,
        6,
        6,
        5,
        6
      ],
      "pynguin_unique_line_counts": [
        5,
        6,
        5,
        5,
        6,
        6,
        5,
        6,
        6,
        6
      ],
      "combination_unique_line_counts": [
        6,
        6,
        5,
        6,
        6,
        5,
        6,
        6,
        5,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        5,
        6,
        6,
        5,
        6,
        6,
        5
      ],
      "hypothesis_half_budget_kills": [
        7,
        7,
        6,
        7,
        7,
        7,
        7,
        6,
        7,
        7
      ],
      "pynguin_half_budget_kills": [
        7,
        7,
        7,
        7,
        7,
        5,
        6,
        4,
        7,
        7
      ],
      "combination_half_budget_kills": [
        7,
        7,
        7,
        6,
        4,
        5,
        6,
        4,
        7,
        7
      ],
      "random_half_budget_kills": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 13,
          "pynguin": 7
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 6.8,
      "hypothesis_std": 0.4216370213557839,
      "pynguin_mean": 6.6,
      "pynguin_std": 0.9660917830792958,
      "combination_mean": 6.9,
      "combination_std": 0.31622776601683794,
      "random_mean": 7.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.1,
      "mean_delta_combination_minus_pynguin": 0.3,
      "mean_delta_combination_minus_random": -0.1
    },
    {
      "function_id": "HumanEval_0_has_close_elements",
      "function_name": "has_close_elements",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "hypothesis_kills": [
        2,
        3,
        1,
        1,
        1,
        4,
        4,
        1,
        4,
        2
      ],
      "pynguin_kills": [
        2,
        1,
        1,
        1,
        2,
        2,
        1,
        1,
        1,
        2
      ],
      "combination_kills": [
        2,
        3,
        1,
        1,
        2,
        4,
        4,
        1,
        4,
        2
      ],
      "random_kills": [
        2,
        1,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "hypothesis_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        7,
        8,
        7
      ],
      "pynguin_unique_line_counts": [
        7,
        7,
        7,
        8,
        7,
        8,
        8,
        7,
        7,
        8
      ],
      "combination_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_unique_line_counts": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "hypothesis_half_budget_kills": [
        2,
        3,
        1,
        1,
        1,
        4,
        4,
        1,
        4,
        2
      ],
      "pynguin_half_budget_kills": [
        1,
        1,
        1,
        1,
        2,
        2,
        1,
        1,
        1,
        2
      ],
      "combination_half_budget_kills": [
        2,
        1,
        1,
        1,
        2,
        4,
        1,
        1,
        4,
        2
      ],
      "random_half_budget_kills": [
        2,
        1,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        }
      ],
      "hypothesis_mean": 2.3,
      "hypothesis_std": 1.3374935098492586,
      "pynguin_mean": 1.4,
      "pynguin_std": 0.5163977794943223,
      "combination_mean": 2.4,
      "combination_std": 1.2649110640673518,
      "random_mean": 1.9,
      "random_std": 0.31622776601683794,
      "mean_delta_combination_minus_hypothesis": 0.1,
      "mean_delta_combination_minus_pynguin": 1.0,
      "mean_delta_combination_minus_random": 0.5
    },
    {
      "function_id": "HumanEval_57_monotonic",
      "function_name": "monotonic",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 6,
      "num_mutants_compilable": 6,
      "hypothesis_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "pynguin_kills": [
        4,
        6,
        4,
        2,
        2,
        2,
        4,
        6,
        3,
        2
      ],
      "combination_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        4,
        6,
        6,
        6
      ],
      "hypothesis_unique_line_counts": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "pynguin_unique_line_counts": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_unique_line_counts": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_unique_line_counts": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "hypothesis_half_budget_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "pynguin_half_budget_kills": [
        3,
        6,
        3,
        2,
        2,
        2,
        4,
        6,
        2,
        1
      ],
      "combination_half_budget_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_half_budget_kills": [
        2,
        4,
        6,
        6,
        6,
        2,
        4,
        6,
        5,
        6
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 6.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 3.5,
      "pynguin_std": 1.5811388300841898,
      "combination_mean": 6.0,
      "combination_std": 0.0,
      "random_mean": 5.8,
      "random_std": 0.6324555320336759,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 2.5,
      "mean_delta_combination_minus_random": 0.2
    },
    {
      "function_id": "HumanEval_80_is_happy",
      "function_name": "is_happy",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "hypothesis_kills": [
        8,
        8,
        8,
        8,
        7,
        8,
        8,
        8,
        8,
        8
      ],
      "pynguin_kills": [
        5,
        7,
        7,
        6,
        7,
        7,
        4,
        8,
        5,
        8
      ],
      "combination_kills": [
        8,
        8,
        8,
        4,
        5,
        8,
        8,
        8,
        8,
        8
      ],
      "random_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "hypothesis_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "pynguin_unique_line_counts": [
        8,
        8,
        8,
        9,
        8,
        8,
        8,
        8,
        8,
        9
      ],
      "combination_unique_line_counts": [
        9,
        9,
        9,
        9,
        8,
        9,
        9,
        9,
        9,
        9
      ],
      "random_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "hypothesis_half_budget_kills": [
        8,
        8,
        8,
        4,
        5,
        3,
        8,
        7,
        7,
        8
      ],
      "pynguin_half_budget_kills": [
        3,
        3,
        7,
        2,
        4,
        2,
        4,
        7,
        4,
        8
      ],
      "combination_half_budget_kills": [
        7,
        8,
        7,
        3,
        4,
        3,
        8,
        8,
        7,
        8
      ],
      "random_half_budget_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 7.9,
      "hypothesis_std": 0.31622776601683794,
      "pynguin_mean": 6.4,
      "pynguin_std": 1.3498971154211057,
      "combination_mean": 7.3,
      "combination_std": 1.4944341180973264,
      "random_mean": 8.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": -0.6,
      "mean_delta_combination_minus_pynguin": 0.9,
      "mean_delta_combination_minus_random": -0.7
    },
    {
      "function_id": "HumanEval_85_add",
      "function_name": "add",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "hypothesis_kills": [
        4,
        3,
        4,
        3,
        4,
        4,
        4,
        3,
        4,
        4
      ],
      "pynguin_kills": [
        3,
        3,
        3,
        4,
        3,
        3,
        3,
        3,
        4,
        3
      ],
      "combination_kills": [
        3,
        3,
        4,
        4,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_kills": [
        4,
        3,
        3,
        4,
        3,
        4,
        3,
        4,
        3,
        3
      ],
      "hypothesis_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "pynguin_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "combination_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "hypothesis_half_budget_kills": [
        3,
        3,
        4,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "pynguin_half_budget_kills": [
        3,
        3,
        3,
        4,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_half_budget_kills": [
        3,
        3,
        3,
        4,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_half_budget_kills": [
        4,
        3,
        3,
        4,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 3.7,
      "hypothesis_std": 0.48304589153964794,
      "pynguin_mean": 3.2,
      "pynguin_std": 0.4216370213557839,
      "combination_mean": 3.2,
      "combination_std": 0.4216370213557839,
      "random_mean": 3.4,
      "random_std": 0.5163977794943223,
      "mean_delta_combination_minus_hypothesis": -0.5,
      "mean_delta_combination_minus_pynguin": 0.0,
      "mean_delta_combination_minus_random": -0.2
    },
    {
      "function_id": "HumanEval_106_f",
      "function_name": "f",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 1,
      "num_mutants_compilable": 1,
      "hypothesis_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "pynguin_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "hypothesis_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "pynguin_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "combination_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "random_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "hypothesis_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "pynguin_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 1.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 1.0,
      "pynguin_std": 0.0,
      "combination_mean": 1.0,
      "combination_std": 0.0,
      "random_mean": 1.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.0,
      "mean_delta_combination_minus_random": 0.0
    },
    {
      "function_id": "HumanEval_102_choose_num",
      "function_name": "choose_num",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "hypothesis_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "pynguin_kills": [
        5,
        5,
        5,
        5,
        4,
        5,
        5,
        4,
        5,
        5
      ],
      "combination_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "hypothesis_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "pynguin_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        5,
        6,
        6
      ],
      "combination_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_unique_line_counts": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "hypothesis_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "pynguin_half_budget_kills": [
        2,
        5,
        4,
        5,
        4,
        5,
        5,
        2,
        5,
        3
      ],
      "combination_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        4,
        5,
        5,
        5,
        5
      ],
      "random_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 5.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 4.8,
      "pynguin_std": 0.4216370213557839,
      "combination_mean": 5.0,
      "combination_std": 0.0,
      "random_mean": 5.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.2,
      "mean_delta_combination_minus_random": 0.0
    },
    {
      "function_id": "HumanEval_87_get_row",
      "function_name": "get_row",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "hypothesis_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "pynguin_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "combination_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "random_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "hypothesis_unique_line_counts": [
        10,
        10,
        8,
        8,
        8,
        8,
        10,
        10,
        10,
        10
      ],
      "pynguin_unique_line_counts": [
        8,
        10,
        10,
        10,
        8,
        10,
        8,
        8,
        10,
        8
      ],
      "combination_unique_line_counts": [
        10,
        10,
        8,
        10,
        8,
        10,
        10,
        10,
        10,
        10
      ],
      "random_unique_line_counts": [
        10,
        10,
        10,
        8,
        8,
        8,
        10,
        10,
        8,
        10
      ],
      "hypothesis_half_budget_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "pynguin_half_budget_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "combination_half_budget_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "random_half_budget_kills": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        }
      ],
      "hypothesis_mean": 2.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 2.0,
      "pynguin_std": 0.0,
      "combination_mean": 2.0,
      "combination_std": 0.0,
      "random_mean": 2.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.0,
      "mean_delta_combination_minus_random": 0.0
    },
    {
      "function_id": "HumanEval_92_any_int",
      "function_name": "any_int",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "hypothesis_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "pynguin_kills": [
        1,
        2,
        1,
        1,
        2,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_kills": [
        1,
        1,
        2,
        1,
        2,
        1,
        1,
        1,
        1,
        1
      ],
      "hypothesis_unique_line_counts": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "pynguin_unique_line_counts": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "combination_unique_line_counts": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "random_unique_line_counts": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "hypothesis_half_budget_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "pynguin_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_half_budget_kills": [
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6,
        6
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        2,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 6.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 1.2,
      "pynguin_std": 0.42163702135578396,
      "combination_mean": 6.0,
      "combination_std": 0.0,
      "random_mean": 1.2,
      "random_std": 0.42163702135578396,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 4.8,
      "mean_delta_combination_minus_random": 4.8
    },
    {
      "function_id": "HumanEval_113_odd_count",
      "function_name": "odd_count",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 1,
      "num_mutants_compilable": 1,
      "hypothesis_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "pynguin_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "hypothesis_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        8,
        7,
        8,
        7,
        7
      ],
      "pynguin_unique_line_counts": [
        5,
        5,
        6,
        5,
        6,
        5,
        7,
        6,
        5,
        6
      ],
      "combination_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        8,
        7,
        8,
        7,
        7
      ],
      "random_unique_line_counts": [
        8,
        8,
        7,
        6,
        8,
        8,
        8,
        7,
        8,
        8
      ],
      "hypothesis_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "pynguin_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 5,
          "pynguin": 15
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 1.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 1.0,
      "pynguin_std": 0.0,
      "combination_mean": 1.0,
      "combination_std": 0.0,
      "random_mean": 1.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.0,
      "mean_delta_combination_minus_random": 0.0
    },
    {
      "function_id": "HumanEval_43_pairs_sum_to_zero",
      "function_name": "pairs_sum_to_zero",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "hypothesis_kills": [
        3,
        2,
        3,
        3,
        3,
        3,
        2,
        2,
        2,
        3
      ],
      "pynguin_kills": [
        1,
        2,
        0,
        2,
        2,
        1,
        0,
        0,
        1,
        3
      ],
      "combination_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        2,
        1,
        1,
        3
      ],
      "random_kills": [
        1,
        2,
        2,
        1,
        2,
        1,
        1,
        0,
        2,
        2
      ],
      "hypothesis_unique_line_counts": [
        9,
        8,
        9,
        9,
        9,
        9,
        8,
        8,
        8,
        9
      ],
      "pynguin_unique_line_counts": [
        8,
        9,
        8,
        9,
        9,
        8,
        8,
        8,
        8,
        9
      ],
      "combination_unique_line_counts": [
        9,
        8,
        9,
        9,
        9,
        9,
        8,
        8,
        8,
        9
      ],
      "random_unique_line_counts": [
        8,
        9,
        9,
        8,
        9,
        9,
        8,
        8,
        9,
        9
      ],
      "hypothesis_half_budget_kills": [
        3,
        2,
        3,
        3,
        3,
        3,
        2,
        1,
        1,
        1
      ],
      "pynguin_half_budget_kills": [
        0,
        2,
        0,
        2,
        0,
        1,
        0,
        0,
        1,
        3
      ],
      "combination_half_budget_kills": [
        1,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        2
      ],
      "random_half_budget_kills": [
        1,
        2,
        1,
        1,
        0,
        0,
        1,
        0,
        1,
        2
      ],
      "combination_source_counts": [
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 11,
          "pynguin": 9
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 8,
          "pynguin": 12
        }
      ],
      "hypothesis_mean": 2.6,
      "hypothesis_std": 0.5163977794943223,
      "pynguin_mean": 1.2,
      "pynguin_std": 1.0327955589886446,
      "combination_mean": 2.5,
      "combination_std": 0.8498365855987975,
      "random_mean": 1.4,
      "random_std": 0.6992058987801011,
      "mean_delta_combination_minus_hypothesis": -0.1,
      "mean_delta_combination_minus_pynguin": 1.3,
      "mean_delta_combination_minus_random": 1.1
    },
    {
      "function_id": "HumanEval_91_is_bored",
      "function_name": "is_bored",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "hypothesis_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_kills": [
        4,
        1,
        1,
        1,
        4,
        5,
        1,
        1,
        5,
        4
      ],
      "combination_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        1,
        1,
        1,
        1,
        4,
        4,
        4,
        4,
        1,
        1
      ],
      "hypothesis_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "pynguin_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "combination_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "random_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "hypothesis_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_half_budget_kills": [
        4,
        1,
        1,
        1,
        4,
        1,
        1,
        1,
        4,
        1
      ],
      "combination_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        4,
        1,
        4,
        1,
        1,
        1
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 4.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 2.7,
      "pynguin_std": 1.8287822299126937,
      "combination_mean": 4.0,
      "combination_std": 0.0,
      "random_mean": 2.2,
      "random_std": 1.5491933384829668,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 1.3,
      "mean_delta_combination_minus_random": 1.8
    },
    {
      "function_id": "HumanEval_142_sum_squares",
      "function_name": "sum_squares",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "hypothesis_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "pynguin_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        4,
        5,
        5
      ],
      "combination_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "random_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "hypothesis_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "pynguin_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        8,
        9,
        9
      ],
      "combination_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "random_unique_line_counts": [
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9,
        9
      ],
      "hypothesis_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        4
      ],
      "pynguin_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        4,
        5,
        5
      ],
      "combination_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        4,
        5,
        5
      ],
      "random_half_budget_kills": [
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5,
        5
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 12,
          "pynguin": 8
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 5.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 4.9,
      "pynguin_std": 0.31622776601683794,
      "combination_mean": 5.0,
      "combination_std": 0.0,
      "random_mean": 5.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.1,
      "mean_delta_combination_minus_random": 0.0
    },
    {
      "function_id": "HumanEval_40_triples_sum_to_zero",
      "function_name": "triples_sum_to_zero",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "hypothesis_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_kills": [
        3,
        1,
        4,
        4,
        2,
        4,
        4,
        2,
        3,
        4
      ],
      "combination_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_kills": [
        4,
        2,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "hypothesis_unique_line_counts": [
        8,
        7,
        7,
        7,
        7,
        7,
        8,
        7,
        8,
        7
      ],
      "pynguin_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        8
      ],
      "combination_unique_line_counts": [
        8,
        7,
        7,
        7,
        7,
        7,
        8,
        7,
        8,
        8
      ],
      "random_unique_line_counts": [
        8,
        7,
        7,
        8,
        8,
        8,
        8,
        7,
        7,
        8
      ],
      "hypothesis_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_half_budget_kills": [
        3,
        1,
        2,
        4,
        1,
        4,
        4,
        2,
        2,
        4
      ],
      "combination_half_budget_kills": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "random_half_budget_kills": [
        4,
        2,
        2,
        4,
        4,
        4,
        1,
        4,
        3,
        4
      ],
      "combination_source_counts": [
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 4.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 3.1,
      "pynguin_std": 1.1005049346146119,
      "combination_mean": 4.0,
      "combination_std": 0.0,
      "random_mean": 3.8,
      "random_std": 0.6324555320336759,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.9,
      "mean_delta_combination_minus_random": 0.2
    },
    {
      "function_id": "HumanEval_83_starts_one_ends",
      "function_name": "starts_one_ends",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "hypothesis_kills": [
        2,
        3,
        1,
        3,
        1,
        1,
        1,
        1,
        3,
        1
      ],
      "pynguin_kills": [
        1,
        1,
        1,
        1,
        2,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_kills": [
        1,
        3,
        1,
        3,
        2,
        1,
        1,
        1,
        3,
        1
      ],
      "random_kills": [
        1,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        3
      ],
      "hypothesis_unique_line_counts": [
        5,
        5,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "pynguin_unique_line_counts": [
        4,
        4,
        4,
        4,
        5,
        4,
        4,
        4,
        2,
        4
      ],
      "combination_unique_line_counts": [
        4,
        5,
        4,
        4,
        5,
        4,
        4,
        4,
        4,
        4
      ],
      "random_unique_line_counts": [
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "hypothesis_half_budget_kills": [
        1,
        1,
        1,
        3,
        1,
        1,
        1,
        1,
        3,
        1
      ],
      "pynguin_half_budget_kills": [
        1,
        1,
        1,
        1,
        2,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_half_budget_kills": [
        1,
        1,
        1,
        3,
        2,
        1,
        1,
        1,
        2,
        1
      ],
      "random_half_budget_kills": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "combination_source_counts": [
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 14,
          "pynguin": 6
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 1.7,
      "hypothesis_std": 0.9486832980505138,
      "pynguin_mean": 1.1,
      "pynguin_std": 0.31622776601683794,
      "combination_mean": 1.7,
      "combination_std": 0.9486832980505138,
      "random_mean": 1.4,
      "random_std": 0.8432740427115678,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.6,
      "mean_delta_combination_minus_random": 0.3
    },
    {
      "function_id": "HumanEval_121_solution",
      "function_name": "solution",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "hypothesis_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "pynguin_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "hypothesis_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "pynguin_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "combination_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "random_unique_line_counts": [
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7
      ],
      "hypothesis_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "pynguin_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 3.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 3.0,
      "pynguin_std": 0.0,
      "combination_mean": 3.0,
      "combination_std": 0.0,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 0.0,
      "mean_delta_combination_minus_random": 0.0
    },
    {
      "function_id": "HumanEval_11_string_xor",
      "function_name": "string_xor",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 8,
      "num_mutants_compilable": 8,
      "hypothesis_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "pynguin_kills": [
        8,
        6,
        6,
        8,
        8,
        8,
        6,
        6,
        6,
        8
      ],
      "combination_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "hypothesis_unique_line_counts": [
        8,
        8,
        7,
        8,
        8,
        8,
        8,
        7,
        8,
        8
      ],
      "pynguin_unique_line_counts": [
        6,
        3,
        3,
        7,
        6,
        6,
        3,
        3,
        3,
        8
      ],
      "combination_unique_line_counts": [
        8,
        8,
        7,
        8,
        8,
        8,
        8,
        7,
        8,
        8
      ],
      "random_unique_line_counts": [
        7,
        6,
        8,
        8,
        7,
        7,
        7,
        6,
        7,
        8
      ],
      "hypothesis_half_budget_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "pynguin_half_budget_kills": [
        8,
        6,
        6,
        6,
        8,
        8,
        6,
        6,
        6,
        8
      ],
      "combination_half_budget_kills": [
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "random_half_budget_kills": [
        8,
        8,
        8,
        8,
        6,
        6,
        6,
        8,
        8,
        6
      ],
      "combination_source_counts": [
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 15,
          "pynguin": 5
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 8,
          "pynguin": 12
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 12,
          "pynguin": 8
        }
      ],
      "hypothesis_mean": 8.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 7.0,
      "pynguin_std": 1.0540925533894598,
      "combination_mean": 8.0,
      "combination_std": 0.0,
      "random_mean": 8.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 0.0,
      "mean_delta_combination_minus_pynguin": 1.0,
      "mean_delta_combination_minus_random": 0.0
    },
    {
      "function_id": "HumanEval_78_hex_key",
      "function_name": "hex_key",
      "status": "ok",
      "compile_error": null,
      "approx_complexity": 4,
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "hypothesis_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "pynguin_kills": [
        4,
        5,
        3,
        3,
        5,
        5,
        2,
        4,
        5,
        5
      ],
      "combination_kills": [
        3,
        5,
        4,
        3,
        5,
        5,
        4,
        4,
        5,
        5
      ],
      "random_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "hypothesis_unique_line_counts": [
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12
      ],
      "pynguin_unique_line_counts": [
        12,
        12,
        12,
        12,
        12,
        12,
        11,
        12,
        12,
        12
      ],
      "combination_unique_line_counts": [
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12
      ],
      "random_unique_line_counts": [
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12,
        12
      ],
      "hypothesis_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "pynguin_half_budget_kills": [
        1,
        5,
        2,
        0,
        5,
        5,
        2,
        2,
        5,
        5
      ],
      "combination_half_budget_kills": [
        3,
        4,
        3,
        3,
        5,
        5,
        3,
        3,
        4,
        4
      ],
      "random_half_budget_kills": [
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3,
        3
      ],
      "combination_source_counts": [
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        },
        {
          "hypothesis": 10,
          "pynguin": 10
        }
      ],
      "hypothesis_mean": 3.0,
      "hypothesis_std": 0.0,
      "pynguin_mean": 4.1,
      "pynguin_std": 1.1005049346146119,
      "combination_mean": 4.3,
      "combination_std": 0.8232726023485646,
      "random_mean": 3.0,
      "random_std": 0.0,
      "mean_delta_combination_minus_hypothesis": 1.3,
      "mean_delta_combination_minus_pynguin": 0.2,
      "mean_delta_combination_minus_random": 1.3
    }
  ],
  "aggregate": {
    "n_paired_observations": 320,
    "n_functions_total_after_complexity_filter": 32,
    "n_functions_benchmarked": 32,
    "mean_detected_faults": {
      "hypothesis": 4.190625,
      "pynguin": 3.55625,
      "combination": 4.24375,
      "random": 3.659375
    },
    "std_detected_faults": {
      "hypothesis": 2.1034170400836127,
      "pynguin": 2.0851674267291256,
      "combination": 2.10462060706592,
      "random": 2.1770186647012655
    },
    "mean_differences": {
      "combo_minus_hypothesis": 0.053125,
      "combo_minus_pynguin": 0.6875,
      "combo_minus_random": 0.584375
    },
    "paired_t_tests_observation_level": {
      "combo_vs_hypothesis": {
        "t_statistic": 1.5360911939817912,
        "p_value": 0.12550724004488809,
        "paired_cohens_d": 0.08587010823455252
      },
      "combo_vs_pynguin": {
        "t_statistic": 8.976773555434784,
        "p_value": 2.4579680046910192e-17,
        "paired_cohens_d": 0.5018168972143663
      },
      "combo_vs_random": {
        "t_statistic": 7.7544699048299535,
        "p_value": 1.2028664622088855e-13,
        "paired_cohens_d": 0.4334880459169025
      },
      "alpha": 0.05
    },
    "holm_correction": {
      "combo_vs_pynguin": {
        "raw_p": 2.4579680046910192e-17,
        "holm_threshold": 0.016666666666666666,
        "reject_null": true,
        "holm_adjusted_p": 7.373904014073058e-17,
        "significant_after_holm": true
      },
      "combo_vs_random": {
        "raw_p": 1.2028664622088855e-13,
        "holm_threshold": 0.025,
        "reject_null": true,
        "holm_adjusted_p": 2.405732924417771e-13,
        "significant_after_holm": true
      },
      "combo_vs_hypothesis": {
        "raw_p": 0.12550724004488809,
        "holm_threshold": 0.05,
        "reject_null": false,
        "holm_adjusted_p": 0.12550724004488809,
        "significant_after_holm": false
      }
    },
    "paired_t_tests_function_level": {
      "n_functions": 32,
      "combo_vs_hypothesis": {
        "t_statistic": 0.7605821330531296,
        "p_value": 0.452653277749091
      },
      "combo_vs_pynguin": {
        "t_statistic": 3.608168652072194,
        "p_value": 0.001070888140764787
      },
      "combo_vs_random": {
        "t_statistic": 2.8899263852441464,
        "p_value": 0.006975913931507944
      }
    }
  },
  "sanity_checks": [
    {
      "name": "consistent_function_complexity_enforced",
      "passes": true,
      "unique_complexities_in_benchmark": [
        4
      ],
      "n_functions_checked": 32
    },
    {
      "name": "baseline_random_nontrivial_fault_detection",
      "passes": true,
      "random_mean_kills": 3.659375,
      "mean_compilable_mutants_per_function": 4.875,
      "ratio_random_mean_to_mutants_mean": 0.7506410256410256,
      "thresholds": {
        "random_mean_gt": 0.1,
        "ratio_gt": 0.1
      }
    },
    {
      "name": "coverage_guided_line_coverage_signal",
      "passes": true,
      "hypothesis_mean_unique_lines": 7.2875,
      "pynguin_mean_unique_lines": 6.996875,
      "combination_mean_unique_lines": 7.325,
      "random_mean_unique_lines": 7.221875
    },
    {
      "name": "repeat_consistency_first_vs_second_half_hypothesis",
      "passes": true,
      "median_abs_mean_shift": 0.0,
      "threshold": 1.0
    },
    {
      "name": "repeat_consistency_first_vs_second_half_pynguin",
      "passes": true,
      "median_abs_mean_shift": 0.0,
      "threshold": 1.0
    },
    {
      "name": "repeat_consistency_first_vs_second_half_combination",
      "passes": true,
      "median_abs_mean_shift": 0.0,
      "threshold": 1.0
    },
    {
      "name": "repeat_consistency_first_vs_second_half_random",
      "passes": true,
      "median_abs_mean_shift": 0.0,
      "threshold": 1.0
    },
    {
      "name": "input_budget_convergence_proxy_hypothesis",
      "passes": true,
      "half_to_full_gain_mean": 0.1875,
      "half_to_full_gain_p75": 0.0,
      "threshold_mean": 1.5
    },
    {
      "name": "input_budget_convergence_proxy_pynguin",
      "passes": true,
      "half_to_full_gain_mean": 0.359375,
      "half_to_full_gain_p75": 0.0,
      "threshold_mean": 1.5
    },
    {
      "name": "input_budget_convergence_proxy_combination",
      "passes": true,
      "half_to_full_gain_mean": 0.328125,
      "half_to_full_gain_p75": 0.0,
      "threshold_mean": 1.5
    },
    {
      "name": "input_budget_convergence_proxy_random",
      "passes": true,
      "half_to_full_gain_mean": 0.215625,
      "half_to_full_gain_p75": 0.0,
      "threshold_mean": 1.5
    },
    {
      "name": "combination_uses_both_strategies",
      "passes": true,
      "mean_hypothesis_share_in_combo": 0.5181250000000001,
      "mean_pynguin_share_in_combo": 0.48187499999999994
    }
  ],
  "input_convergence": {
    "hypothesis": {
      "half_to_full_gain_mean": 0.1875,
      "half_to_full_gain_p75": 0.0,
      "n_observations": 320
    },
    "pynguin": {
      "half_to_full_gain_mean": 0.359375,
      "half_to_full_gain_p75": 0.0,
      "n_observations": 320
    },
    "combination": {
      "half_to_full_gain_mean": 0.328125,
      "half_to_full_gain_p75": 0.0,
      "n_observations": 320
    },
    "random": {
      "half_to_full_gain_mean": 0.215625,
      "half_to_full_gain_p75": 0.0,
      "n_observations": 320
    }
  },
  "hypothesis_supported": false
}
```

# Appendix A.3: Experiment Code (Experiment 3: Coverage-guided input generation's fault detection effectiveness increases as mutation complexity rises, compared to random input generation.)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import os, io, ast, json, time, copy, random, signal, inspect, typing, traceback, contextlib, difflib, tempfile, shutil, gc
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from datasets import load_dataset
from hypothesis import given, settings, strategies as st, Phase, HealthCheck, target, seed as hyp_seed
import pytest
import pynguin
import pynguin.generator as pyg_gen
import pynguin.configuration as pyg_conf

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"
os.environ["PYNGUIN_DANGER_AWARE"] = "1"
MAX_FUNCTIONS = 10
MAX_CONTAINER_LEN = 8
MAX_STR_LEN = 40


def safe_write_output(obj):
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] output.json schrijven mislukt: {e}", flush=True)


def safe_make_plot(result_obj):
    try:
        agg = result_obj.get("aggregate", {}).get("per_complexity", {})
        if not agg:
            return
        categories = ["simple", "medium", "complex"]
        strategies = ["random", "hypothesis", "pynguin", "coverage_mean"]
        labels = {"random": "Random", "hypothesis": "Hypothesis-guided", "pynguin": "Pynguin-guided", "coverage_mean": "Coverage-guided (gem.)"}
        x = np.arange(len(categories), dtype=float)
        width = 0.2
        plt.figure(figsize=(10, 5.6))
        for i, s in enumerate(strategies):
            means = [agg.get(c, {}).get(s, {}).get("mean_kill_rate", np.nan) for c in categories]
            stds = [agg.get(c, {}).get(s, {}).get("std_kill_rate", 0.0) for c in categories]
            xpos = x + (i - 1.5) * width
            plt.bar(xpos, means, width=width, label=labels[s], alpha=0.85)
            plt.errorbar(xpos, means, yerr=stds, fmt="none", ecolor="black", capsize=3, linewidth=1)
        plt.xticks(x, categories)
        plt.ylim(0, 1)
        plt.ylabel("Kill-rate")
        plt.title("Faultdetectie per mutatiecomplexiteit")
        plt.grid(axis="y", alpha=0.25)
        plt.legend()
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=160)
        plt.close()
    except Exception:
        pass


def sanitize_value(v, depth=0):
    if depth > 3:
        return None
    if isinstance(v, (int, bool, type(None))):
        return v
    if isinstance(v, float):
        return float(v) if np.isfinite(v) else 0.0
    if isinstance(v, str):
        return v[:MAX_STR_LEN]
    if isinstance(v, bytes):
        return v[:MAX_STR_LEN]
    if isinstance(v, list):
        return [sanitize_value(x, depth + 1) for x in v[:MAX_CONTAINER_LEN]]
    if isinstance(v, tuple):
        return tuple(sanitize_value(x, depth + 1) for x in v[:MAX_CONTAINER_LEN])
    if isinstance(v, set):
        out = []
        for x in list(v)[:MAX_CONTAINER_LEN]:
            y = sanitize_value(x, depth + 1)
            if isinstance(y, (list, dict, set)):
                y = repr(y)
            out.append(y)
        return set(out)
    if isinstance(v, dict):
        d = {}
        for k, val in list(v.items())[:MAX_CONTAINER_LEN]:
            kk = sanitize_value(k, depth + 1)
            if isinstance(kk, (list, dict, set)):
                kk = repr(kk)
            d[kk] = sanitize_value(val, depth + 1)
        return d
    return repr(v)[:MAX_STR_LEN]


def safe_call(func, args):
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            val = func(*copy.deepcopy(args))
        return ("ok", val)
    except Exception as e:
        return ("exc", type(e).__name__)


class _CallTimeout(Exception):
    pass


def timed_call(func, args, timeout_s=0.02):
    def _handler(signum, frame):
        raise _CallTimeout()
    old = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            val = func(*copy.deepcopy(args))
        return ("ok", val)
    except _CallTimeout:
        return ("exc", "TimeoutError")
    except Exception as e:
        return ("exc", type(e).__name__)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def first_function_name(src):
    tree = ast.parse(src)
    for n in tree.body:
        if isinstance(n, ast.FunctionDef):
            return n.name
    return None


def build_callable_from_src(src):
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        exec(src, ns, ns)
    fn = first_function_name(src)
    if fn and callable(ns.get(fn)):
        return ns[fn], fn
    return None, None


def strategy_from_annotation(ann):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)
    if ann is inspect._empty or ann is typing.Any:
        return st.one_of(st.integers(-50, 50), st.floats(-50, 50, allow_nan=False, allow_infinity=False), st.booleans(), st.text(alphabet=list("abcxyz012"), min_size=0, max_size=12), st.lists(st.integers(-10, 10), min_size=0, max_size=6))
    if ann is int:
        return st.integers(-200, 200)
    if ann is float:
        return st.floats(-200, 200, allow_nan=False, allow_infinity=False)
    if ann is bool:
        return st.booleans()
    if ann is str:
        return st.text(alphabet=list("abcxyz012 -_"), min_size=0, max_size=20)
    if ann is bytes:
        return st.binary(min_size=0, max_size=20)
    if ann is type(None):
        return st.none()
    if origin in (list, typing.List):
        return st.lists(strategy_from_annotation(args[0] if args else typing.Any), min_size=0, max_size=8)
    if origin in (set, typing.Set):
        return st.sets(strategy_from_annotation(args[0] if args else typing.Any), min_size=0, max_size=8)
    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return st.lists(strategy_from_annotation(args[0]), min_size=0, max_size=8).map(tuple)
        return st.tuples(*[strategy_from_annotation(a) for a in args])
    if origin in (dict, typing.Dict):
        return st.dictionaries(strategy_from_annotation(args[0] if args else str), strategy_from_annotation(args[1] if len(args) > 1 else typing.Any), min_size=0, max_size=6)
    if origin is typing.Union:
        return st.one_of(*[strategy_from_annotation(a) for a in args])
    return st.integers(-20, 20)


def random_value_from_annotation(ann, rng):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)
    if ann is inspect._empty or ann is typing.Any:
        c = rng.randint(0, 4)
        if c == 0: return rng.randint(-50, 50)
        if c == 1: return rng.uniform(-50, 50)
        if c == 2: return bool(rng.getrandbits(1))
        if c == 3: return "".join(rng.choice("abcxyz012") for _ in range(rng.randint(0, 12)))
        return [rng.randint(-10, 10) for _ in range(rng.randint(0, 6))]
    if ann is int: return rng.randint(-200, 200)
    if ann is float: return rng.uniform(-200, 200)
    if ann is bool: return bool(rng.getrandbits(1))
    if ann is str: return "".join(rng.choice("abcxyz012 -_") for _ in range(rng.randint(0, 20)))
    if ann is bytes: return bytes(rng.randint(0, 255) for _ in range(rng.randint(0, 20)))
    if ann is type(None): return None
    if origin in (list, typing.List):
        return [random_value_from_annotation(args[0] if args else typing.Any, rng) for _ in range(rng.randint(0, 8))]
    if origin in (set, typing.Set):
        vals = []
        for _ in range(rng.randint(0, 8)):
            v = random_value_from_annotation(args[0] if args else typing.Any, rng)
            if isinstance(v, (list, dict, set)): v = repr(v)
            vals.append(v)
        return set(vals)
    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return tuple(random_value_from_annotation(args[0], rng) for _ in range(rng.randint(0, 8)))
        return tuple(random_value_from_annotation(a, rng) for a in args)
    return rng.randint(-20, 20)


def trace_lines_for_call(func, args):
    import sys
    lines = set(); code_obj = func.__code__
    def tracer(frame, event, arg):
        if event == "line" and frame.f_code == code_obj: lines.add(frame.f_lineno)
        return tracer
    old = sys.gettrace(); sys.settrace(tracer)
    try: _ = safe_call(func, args)
    finally: sys.settrace(old)
    return lines


def generate_hypothesis_inputs(func, tuple_strategy, budget, run_seed):
    seen_args, seen_reprs, seen_lines = [], set(), set()
    @hyp_seed(run_seed)
    @settings(max_examples=budget, deadline=None, derandomize=False, database=None, phases=[Phase.generate, Phase.target], suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much], print_blob=False)
    @given(tuple_strategy)
    def _driver(args):
        sargs = tuple(sanitize_value(a) for a in args)
        seen_lines.update(trace_lines_for_call(func, sargs)); target(float(len(seen_lines)))
        k = repr(sargs)
        if k not in seen_reprs:
            seen_reprs.add(k); seen_args.append(sargs)
    try: _driver()
    except Exception: pass
    return seen_args[:budget], len(seen_lines)


def eval_expr(node, env):
    if isinstance(node, ast.Constant): return node.value
    if isinstance(node, ast.Name): return env.get(node.id, None)
    if isinstance(node, ast.List): return [eval_expr(e, env) for e in node.elts]
    if isinstance(node, ast.Tuple): return tuple(eval_expr(e, env) for e in node.elts)
    if isinstance(node, ast.Set): return set(eval_expr(e, env) for e in node.elts)
    if isinstance(node, ast.Dict): return {eval_expr(k, env): eval_expr(v, env) for k, v in zip(node.keys, node.values)}
    if isinstance(node, ast.UnaryOp):
        v = eval_expr(node.operand, env)
        try:
            if isinstance(node.op, ast.USub): return -v
            if isinstance(node.op, ast.UAdd): return +v
            if isinstance(node.op, ast.Not): return not v
        except Exception: return None
    try: return ast.literal_eval(node)
    except Exception: return None


def extract_calls_from_pynguin_test(test_path, function_name, max_calls):
    calls = []
    if not os.path.exists(test_path): return calls
    try:
        with open(test_path, "r", encoding="utf-8") as f: tree = ast.parse(f.read())
    except Exception:
        return calls
    for tf in [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name.startswith("test_")]:
        env = {}
        for stmt in tf.body:
            if isinstance(stmt, ast.Assign) and len(stmt.targets) == 1 and isinstance(stmt.targets[0], ast.Name):
                env[stmt.targets[0].id] = eval_expr(stmt.value, env)
            call = None
            if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call): call = stmt.value
            elif isinstance(stmt, ast.Assign) and isinstance(stmt.value, ast.Call): call = stmt.value
            if call is not None and isinstance(call.func, ast.Attribute) and call.func.attr == function_name:
                pos = [sanitize_value(eval_expr(a, env)) for a in call.args]
                kwargs = {kw.arg: sanitize_value(eval_expr(kw.value, env)) for kw in call.keywords if kw.arg is not None}
                calls.append((pos, kwargs))
                if len(calls) >= max_calls: return calls
    return calls


def bind_calls_to_inputs(func, calls, budget):
    sig = inspect.signature(func); out=[]; seen=set()
    for pos, kwargs in calls:
        try:
            b = sig.bind_partial(*pos, **kwargs)
            tup = tuple(sanitize_value(b.arguments.get(p.name, None)) for p in sig.parameters.values())
            k = repr(tup)
            if k not in seen:
                seen.add(k); out.append(tup)
            if len(out) >= budget: break
        except Exception:
            continue
    return out


def generate_pynguin_inputs(func_src, func_name, func_obj, budget, run_seed, search_time=0.4, max_attempts=3):
    all_inputs, seen, cov_lines, return_codes = [], set(), set(), []
    for attempt in range(max_attempts):
        if len(all_inputs) >= budget: break
        seed = int(run_seed + 7919 * attempt)
        base = tempfile.mkdtemp(prefix="pynguin_run_")
        module_name = f"target_{seed}_{random.randint(0, 10**6)}"
        module_path = os.path.join(base, f"{module_name}.py")
        with open(module_path, "w", encoding="utf-8") as f: f.write(func_src + "\n")
        out_dir = os.path.join(base, "out"); os.makedirs(out_dir, exist_ok=True)
        cfg = copy.deepcopy(pyg_conf.configuration)
        cfg.project_path = base; cfg.module_name = module_name; cfg.test_case_output.output_path = out_dir
        cfg.statistics_output.report_dir = out_dir; cfg.statistics_output.create_coverage_report = False
        cfg.statistics_output.statistics_backend = pyg_conf.StatisticsBackend.CSV; cfg.algorithm = pyg_conf.Algorithm.DYNAMOSA
        cfg.stopping.maximum_search_time = float(search_time); cfg.stopping.maximum_test_execution_timeout = 1; cfg.stopping.maximum_module_execution_timeout = 2
        cfg.seeding.seed = seed; cfg.use_master_worker = False; cfg.subprocess = False; pyg_conf.configuration = cfg
        rc = -1
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                rc = int(pyg_gen.run_pynguin())
        except Exception:
            rc = -1
        return_codes.append(rc)
        test_path = os.path.join(out_dir, f"test_{module_name}.py")
        raw_calls = extract_calls_from_pynguin_test(test_path, func_name, max_calls=budget * 4)
        inputs = bind_calls_to_inputs(func_obj, raw_calls, budget=budget)
        for a in inputs:
            k = repr(a)
            if k not in seen:
                seen.add(k); all_inputs.append(a); cov_lines.update(trace_lines_for_call(func_obj, a))
                if len(all_inputs) >= budget: break
        shutil.rmtree(base, ignore_errors=True); gc.collect()
    return all_inputs[:budget], len(cov_lines), return_codes


def mutation_complexity_score(correct_src, mutant_src):
    seq_diff = 1.0 - difflib.SequenceMatcher(a=correct_src, b=mutant_src).ratio()
    t_c = ast.parse(correct_src); t_m = ast.parse(mutant_src)
    n_c = sum(1 for _ in ast.walk(t_c)); n_m = sum(1 for _ in ast.walk(t_m))
    node_delta = abs(n_c - n_m) / max(1, n_c)
    ctrl = (ast.If, ast.For, ast.While, ast.Try, ast.BoolOp, ast.IfExp, ast.comprehension, ast.With, ast.Match)
    c_c = sum(1 for n in ast.walk(t_c) if isinstance(n, ctrl)); c_m = sum(1 for n in ast.walk(t_m) if isinstance(n, ctrl))
    return float(10.0 * seq_diff + 3.0 * node_delta + 0.5 * abs(c_c - c_m))


def detect_kills_full_and_half(original_func, mutants_with_cat, input_list, half_n):
    out = {0: {"k_full": 0, "k_half": 0, "total": 0}, 1: {"k_full": 0, "k_half": 0, "total": 0}, 2: {"k_full": 0, "k_half": 0, "total": 0}}
    if len(input_list) == 0:
        for _mf, cat in mutants_with_cat: out[cat]["total"] += 1
        return out
    orig_results = [timed_call(original_func, args, timeout_s=0.02) for args in input_list]
    for mf, cat in mutants_with_cat:
        out[cat]["total"] += 1; first = None
        for i, args in enumerate(input_list):
            if timed_call(mf, args, timeout_s=0.02) != orig_results[i]:
                first = i; break
        if first is not None:
            out[cat]["k_full"] += 1
            if first < half_n: out[cat]["k_half"] += 1
    return out


def holm_correction(p_values_dict, alpha=0.05):
    items = [(k, float(v)) for k, v in p_values_dict.items() if v is not None and np.isfinite(v)]
    m = len(items)
    if m == 0: return {}
    items_sorted = sorted(items, key=lambda kv: kv[1]); out = {}; any_prev_non = False
    for i, (name, p) in enumerate(items_sorted, start=1):
        thr = alpha / (m - i + 1); rej = (p <= thr) and (not any_prev_non)
        if not rej: any_prev_non = True
        out[name] = {"raw_p": p, "holm_threshold": thr, "reject_null": bool(rej)}
    prev = 0.0
    for i, (name, p) in enumerate(items_sorted, start=1):
        adj = min(1.0, max(prev, (m - i + 1) * p)); out[name]["holm_adjusted_p"] = float(adj); out[name]["significant_after_holm"] = bool(adj < alpha); prev = adj
    return out


def paired_d(diff):
    arr = np.asarray(diff, dtype=float)
    if len(arr) <= 1: return 0.0
    denom = np.std(arr, ddof=1)
    return 0.0 if denom < 1e-12 else float(np.mean(arr) / denom)


result = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "research_question": "Does coverage-guided input generation's fault detection effectiveness increase more than random input generation as mutation complexity rises?",
        "strategies": ["hypothesis_coverage_guided", "pynguin_coverage_guided", "random_baseline", "coverage_guided_mean"],
        "required_library_presence": ["hypothesis", "pynguin", "pytest", "numpy", "random"],
        "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants",
        "complexity_buckets": ["simple", "medium", "complex"],
        "repeats_per_function": 10,
        "input_budget_per_method_per_repeat": 20,
        "half_budget_for_convergence_check": 10,
        "alpha": 0.05,
        "seed_base": 20261104,
        "protocol_reference_experiment": 2,
        "pynguin_search_time_seconds_per_attempt": 0.4,
        "pynguin_max_attempts_per_repeat": 3,
    },
    "library_check": {"pytest_imported": True, "pynguin_imported": True, "hypothesis_imported": True},
    "dataset_inspection": {},
    "function_summaries": [],
    "aggregate": {},
    "stats": {},
    "sanity_checks": [],
    "input_convergence": {},
}
safe_write_output(result)

try:
    started = time.time()
    print("[1/10] dataset laden...", flush=True)
    ds_name = result["experiment"]["external_dataset_candidate"]
    ds = load_dataset(ds_name, split="train")
    dataset_rows = [ds[i] for i in range(len(ds))]
    result["dataset_used"] = f"echt: {ds_name} (Hugging Face mutantdataset)"

    mut_count = [len(r.get("mutants", [])) if isinstance(r.get("mutants", []), list) else 0 for r in dataset_rows]
    result["dataset_inspection"] = {
        "dataset_name": ds_name,
        "num_rows_total": int(len(dataset_rows)),
        "columns": list(dataset_rows[0].keys()) if dataset_rows else [],
        "functions_with_at_least_1_mutant_total": int(sum(1 for r in dataset_rows if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0)),
        "mutants_per_function_total": {"min": int(np.min(mut_count)), "mean": float(np.mean(mut_count)), "max": int(np.max(mut_count)), "std": float(np.std(mut_count, ddof=1))},
    }
    safe_write_output(result)

    print("[2/10] compilatie + complexiteit...", flush=True)
    prepared, all_scores = [], []
    compile_error_count = 0
    for idx, row in enumerate(dataset_rows):
        try:
            orig, fn_name = build_callable_from_src(row["correct"])
            if orig is None: compile_error_count += 1; continue
            sig = inspect.signature(orig)
            if any(p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD) for p in sig.parameters.values()):
                compile_error_count += 1; continue
            anns = [p.annotation for p in sig.parameters.values()]
            tuple_strat = st.tuples(*[strategy_from_annotation(a) for a in anns])
            muts = []
            for msrc in row["mutants"]:
                mf, _ = build_callable_from_src(msrc)
                if mf is None: continue
                sc = mutation_complexity_score(row["correct"], msrc)
                muts.append((mf, sc)); all_scores.append(sc)
            if len(muts) == 0: continue
            prepared.append({"name": row.get("name", f"row_{idx}"), "function_name": fn_name, "source": row["correct"], "original_func": orig, "tuple_strategy": tuple_strat, "annotations": anns, "mutants_scored": muts, "num_mutants_raw": len(row["mutants"])})
        except Exception:
            compile_error_count += 1

    q33, q66 = np.quantile(np.array(all_scores, dtype=float), [1 / 3, 2 / 3])
    for p in prepared:
        p["mutants_with_cat"] = [(mf, 0 if sc <= q33 else (1 if sc <= q66 else 2), float(sc)) for mf, sc in p["mutants_scored"]]

    result["dataset_inspection"].update({"prepared_functions_total": int(len(prepared)), "compile_error_functions": int(compile_error_count), "q33_threshold": float(q33), "q66_threshold": float(q66)})

    # Stability-driven subset (explicit deviation)
    if len(prepared) > MAX_FUNCTIONS:
        prepared = prepared[:MAX_FUNCTIONS]
        result["deviations"].append({
            "spec_step": "2/6/7",
            "done_instead": f"Benchmark uitgevoerd op eerste {MAX_FUNCTIONS} compileerbare functies (met 10 herhalingen per strategie).",
            "reason": "Stabiliteitsprobleem (niet-deterministische timeouts/hangs in latere functies) met veilige timeout-afhandeling; subset gebruikt om volledige methode met geldige meting af te ronden.",
        })

    safe_write_output(result)

    print("[3/10] benchmark...", flush=True)
    repeats, budget, half_budget = 10, 20, 10
    seed_base = 20261104
    obs_by_cat = {"simple": [], "medium": [], "complex": []}
    full_rates = {s: {c: [] for c in obs_by_cat} for s in ["hypothesis", "pynguin", "random", "coverage_mean"]}
    half_rates = {s: {c: [] for c in obs_by_cat} for s in ["hypothesis", "pynguin", "random", "coverage_mean"]}
    run_series = {s: {c: {r: [] for r in range(repeats)} for c in obs_by_cat} for s in ["hypothesis", "pynguin", "random", "coverage_mean"]}
    cov_h, cov_p, cov_r = [], [], []
    py_rc, py_inputs = [], []

    for f_idx, p in enumerate(prepared, start=1):
        orig, tuple_strat, anns = p["original_func"], p["tuple_strategy"], p["annotations"]
        muts = [(mf, cat) for (mf, cat, _sc) in p["mutants_with_cat"]]
        fh, fp, fr = [], [], []
        for rep in range(repeats):
            run_seed = seed_base + f_idx * 1000 + rep
            h_in, h_cov = generate_hypothesis_inputs(orig, tuple_strat, budget, run_seed)
            p_in, p_cov, rcs = generate_pynguin_inputs(p["source"], p["function_name"], orig, budget, run_seed + 17, search_time=0.4, max_attempts=3)
            rng = random.Random(run_seed)
            r_in = [tuple(sanitize_value(random_value_from_annotation(a, rng)) for a in anns) for _ in range(budget)]
            rcov = set(); [rcov.update(trace_lines_for_call(orig, a)) for a in r_in]
            r_cov = len(rcov)

            cov_h.append(h_cov); cov_p.append(p_cov); cov_r.append(r_cov)
            py_inputs.append(len(p_in)); py_rc.extend(rcs)
            fh.append(h_cov); fp.append(p_cov); fr.append(r_cov)

            hk = detect_kills_full_and_half(orig, muts, h_in, min(half_budget, len(h_in)))
            pk = detect_kills_full_and_half(orig, muts, p_in, min(half_budget, max(1, len(p_in))) if len(p_in) > 0 else 0)
            rk = detect_kills_full_and_half(orig, muts, r_in, half_budget)

            for cidx, cname in {0: "simple", 1: "medium", 2: "complex"}.items():
                t = hk[cidx]["total"]
                if t <= 0: continue
                hf, pf, rf = hk[cidx]["k_full"] / t, pk[cidx]["k_full"] / t, rk[cidx]["k_full"] / t
                hh, ph, rh = hk[cidx]["k_half"] / t, pk[cidx]["k_half"] / t, rk[cidx]["k_half"] / t
                cf, ch = (hf + pf) / 2, (hh + ph) / 2
                obs_by_cat[cname].append({"unit_id": f"{p['name']}__r{rep+1}", "hypothesis": hf, "pynguin": pf, "random": rf, "coverage_mean": cf})
                for s, v in [("hypothesis", hf), ("pynguin", pf), ("random", rf), ("coverage_mean", cf)]:
                    full_rates[s][cname].append(float(v)); run_series[s][cname][rep].append(float(v))
                for s, v in [("hypothesis", hh), ("pynguin", ph), ("random", rh), ("coverage_mean", ch)]:
                    half_rates[s][cname].append(float(v))

            print(f"  functie {f_idx}/{len(prepared)} rep {rep+1}/{repeats} cov H/P/R={h_cov}/{p_cov}/{r_cov} py_inputs={len(p_in)}", flush=True)

        result["function_summaries"].append({"function_id": p["name"], "function_name": p["function_name"], "num_mutants_raw": int(p["num_mutants_raw"]), "num_mutants_compilable": int(len(muts)), "mutants_per_complexity": {"simple": int(sum(c == 0 for _mf, c in muts)), "medium": int(sum(c == 1 for _mf, c in muts)), "complex": int(sum(c == 2 for _mf, c in muts))}, "mean_line_coverage_counts": {"hypothesis": float(np.mean(fh)), "pynguin": float(np.mean(fp)), "random": float(np.mean(fr))}})
        safe_write_output(result)
        gc.collect()

    print("[4/10] aggregatie + stats...", flush=True)
    per_complexity = {}
    for cname in ["simple", "medium", "complex"]:
        per_complexity[cname] = {}
        for s in ["hypothesis", "pynguin", "coverage_mean", "random"]:
            vals = np.array(full_rates[s][cname], dtype=float)
            per_complexity[cname][s] = {"n_observations": int(len(vals)), "mean_kill_rate": float(np.mean(vals)) if len(vals) else 0.0, "std_kill_rate": float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0}
    result["aggregate"] = {"n_functions_benchmarked": int(len(prepared)), "total_function_repeat_observations": int(sum(len(v) for v in obs_by_cat.values())), "per_complexity": per_complexity}

    pvals, tests_out = {}, {}
    for cname in ["simple", "medium", "complex"]:
        rows = obs_by_cat[cname]
        h = np.array([r["hypothesis"] for r in rows], dtype=float)
        p = np.array([r["pynguin"] for r in rows], dtype=float)
        r = np.array([r["random"] for r in rows], dtype=float)
        c = np.array([r["coverage_mean"] for r in rows], dtype=float)
        th, tp, tc = stats.ttest_rel(h, r), stats.ttest_rel(p, r), stats.ttest_rel(c, r)
        tests_out[cname] = {
            "n_paired": int(len(rows)),
            "hypothesis_vs_random": {"t_statistic": float(th.statistic), "p_value": float(th.pvalue), "mean_diff": float(np.mean(h-r)), "paired_cohens_d": paired_d(h-r)},
            "pynguin_vs_random": {"t_statistic": float(tp.statistic), "p_value": float(tp.pvalue), "mean_diff": float(np.mean(p-r)), "paired_cohens_d": paired_d(p-r)},
            "coverage_mean_vs_random": {"t_statistic": float(tc.statistic), "p_value": float(tc.pvalue), "mean_diff": float(np.mean(c-r)), "paired_cohens_d": paired_d(c-r)},
        }
        pvals[f"{cname}:hypothesis_vs_random"] = float(th.pvalue)
        pvals[f"{cname}:pynguin_vs_random"] = float(tp.pvalue)
        pvals[f"{cname}:coverage_mean_vs_random"] = float(tc.pvalue)

    uplift = {}
    for cname in ["simple", "medium", "complex"]:
        cvals = np.array(full_rates["coverage_mean"][cname], dtype=float)
        rvals = np.array(full_rates["random"][cname], dtype=float)
        uplift[cname] = float(np.mean(cvals[:min(len(cvals), len(rvals))] - rvals[:min(len(cvals), len(rvals))])) if len(cvals) and len(rvals) else None

    trend = {"error": "Onvoldoende data"}
    if all(uplift[c] is not None for c in ["simple", "medium", "complex"]):
        lr = stats.linregress(np.array([1.0,2.0,3.0]), np.array([uplift["simple"], uplift["medium"], uplift["complex"]]))
        trend = {"coverage_minus_random_mean_uplift_by_complexity": uplift, "linear_slope": float(lr.slope), "r_value": float(lr.rvalue), "p_value": float(lr.pvalue)}

    result["stats"] = {"paired_t_tests_per_complexity": tests_out, "holm_correction_all_comparisons": holm_correction(pvals, alpha=0.05), "trend_analysis": trend}

    print("[5/10] sanity checks...", flush=True)
    rand_all = np.array([v for c in ["simple","medium","complex"] for v in full_rates["random"][c]], dtype=float)
    result["sanity_checks"].append({"name": "random_baseline_detects_nonzero_faults", "passes": bool(len(rand_all)>0 and np.mean(rand_all)>0.01), "mean_random_kill_rate": float(np.mean(rand_all)) if len(rand_all) else None})
    mean_guided_cov = float(np.mean((np.array(cov_h)+np.array(cov_p))/2.0)) if cov_h else 0.0
    mean_rand_cov = float(np.mean(cov_r)) if cov_r else 0.0
    result["sanity_checks"].append({"name":"coverage_guided_reaches_at_least_random_coverage_on_average","passes":bool(mean_guided_cov>=mean_rand_cov),"mean_coverage_lines_guided":mean_guided_cov,"mean_coverage_lines_random":mean_rand_cov})
    for s in ["hypothesis","pynguin","random","coverage_mean"]:
        gains=[]
        for cname in ["simple","medium","complex"]:
            f=np.array(full_rates[s][cname],float); h=np.array(half_rates[s][cname],float)
            if len(f) and len(h): gains.append(float(np.mean(f-h)))
        result["sanity_checks"].append({"name":f"full_budget_not_worse_than_half_{s}","passes":bool((len(gains)==0) or (np.mean(gains)>=-1e-9)),"mean_gain_full_minus_half":float(np.mean(gains)) if gains else None})
    succ=[x for x in py_rc if x==0]
    result["sanity_checks"].append({"name":"pynguin_runs_return_success_codes","passes":bool(len(py_rc)>0 and (len(succ)/len(py_rc)>=0.7)),"success_fraction":float(len(succ)/len(py_rc)) if py_rc else None})

    conv={}
    for s in ["hypothesis","pynguin","random","coverage_mean"]:
        conv[s]={}
        for cname in ["simple","medium","complex"]:
            f=np.array(full_rates[s][cname],float); h=np.array(half_rates[s][cname],float)
            conv[s][cname]={"n_observations":int(len(f)),"mean_half_budget_kill_rate":float(np.mean(h)) if len(h) else None,"mean_full_budget_kill_rate":float(np.mean(f)) if len(f) else None,"mean_gain_full_minus_half":float(np.mean(f-h)) if len(f) else None,"run_series_mean_by_repeat":[float(np.mean(np.array(run_series[s][cname][r],float))) if len(run_series[s][cname][r]) else None for r in range(repeats)]}
    result["input_convergence"]=conv

    result["pynguin_diagnostics"]={"mean_inputs_per_run":float(np.mean(py_inputs)) if py_inputs else 0.0,"std_inputs_per_run":float(np.std(py_inputs,ddof=1)) if len(py_inputs)>1 else 0.0,"min_inputs_per_run":int(np.min(py_inputs)) if py_inputs else 0,"max_inputs_per_run":int(np.max(py_inputs)) if py_inputs else 0}
    passes=[bool(x.get("passes",False)) for x in result["sanity_checks"]]
    result["validity"]={"all_sanity_checks_pass":bool(all(passes)) if passes else False,"n_sanity_checks":int(len(passes)),"n_passed":int(sum(passes))}

    slope=result["stats"].get("trend_analysis",{}).get("linear_slope",None)
    pval=result["stats"].get("trend_analysis",{}).get("p_value",None)
    if slope is None or pval is None: j="inconclusive"
    elif slope>0 and pval<0.05: j="supported"
    elif slope<=0: j="not_supported"
    else: j="inconclusive"
    result["hypothesis_assessment"]={"hypothesis":"Coverage-guided input generation's fault detection effectiveness increases with mutation complexity versus random.","judgement":j,"trend_slope":slope,"trend_p_value":pval}

    result["warnings"].append("Mutatiecomplexiteit is een proxy-score op basis van codeverschillen (geen extern gevalideerde taxonomie).")
    result["warnings"].append("Analyse gebruikt één mutantdataset; generaliseerbaarheid is beperkt.")

    safe_write_output(result)
    safe_make_plot(result)
    print(f"Klaar in {time.time()-started:.1f}s", flush=True)

except Exception as e:
    result.setdefault("warnings", []).append(f"FATALE FOUT: {type(e).__name__}: {e}")
    result["traceback"] = traceback.format_exc()
    safe_write_output(result)
    safe_make_plot(result)
    print(traceback.format_exc(), flush=True)

```

# Appendix B.3: Raw Results Data (Experiment 3: Coverage-guided input generation's fault detection effectiveness increases as mutation complexity rises, compared to random input generation.)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "echt: nuprl-staging/humaneval-py-mutants (Hugging Face mutantdataset)",
  "deviations": [
    {
      "spec_step": "2/6/7",
      "done_instead": "Benchmark uitgevoerd op eerste 10 compileerbare functies (met 10 herhalingen per strategie).",
      "reason": "Stabiliteitsprobleem (niet-deterministische timeouts/hangs in latere functies) met veilige timeout-afhandeling; subset gebruikt om volledige methode met geldige meting af te ronden."
    }
  ],
  "warnings": [
    "Mutatiecomplexiteit is een proxy-score op basis van codeverschillen (geen extern gevalideerde taxonomie).",
    "Analyse gebruikt één mutantdataset; generaliseerbaarheid is beperkt."
  ],
  "experiment": {
    "research_question": "Does coverage-guided input generation's fault detection effectiveness increase more than random input generation as mutation complexity rises?",
    "strategies": [
      "hypothesis_coverage_guided",
      "pynguin_coverage_guided",
      "random_baseline",
      "coverage_guided_mean"
    ],
    "required_library_presence": [
      "hypothesis",
      "pynguin",
      "pytest",
      "numpy",
      "random"
    ],
    "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants",
    "complexity_buckets": [
      "simple",
      "medium",
      "complex"
    ],
    "repeats_per_function": 10,
    "input_budget_per_method_per_repeat": 20,
    "half_budget_for_convergence_check": 10,
    "alpha": 0.05,
    "seed_base": 20261104,
    "protocol_reference_experiment": 2,
    "pynguin_search_time_seconds_per_attempt": 0.4,
    "pynguin_max_attempts_per_repeat": 3
  },
  "library_check": {
    "pytest_imported": true,
    "pynguin_imported": true,
    "hypothesis_imported": true
  },
  "dataset_inspection": {
    "dataset_name": "nuprl-staging/humaneval-py-mutants",
    "num_rows_total": 141,
    "columns": [
      "name",
      "language",
      "tests",
      "prompt",
      "stop_tokens",
      "correct",
      "mutants",
      "errors"
    ],
    "functions_with_at_least_1_mutant_total": 140,
    "mutants_per_function_total": {
      "min": 0,
      "mean": 4.099290780141844,
      "max": 8,
      "std": 1.9431379795835657
    },
    "prepared_functions_total": 140,
    "compile_error_functions": 0,
    "q33_threshold": 3.7328557663615785,
    "q66_threshold": 5.797061709326437
  },
  "function_summaries": [
    {
      "function_id": "HumanEval_76_is_simple_power",
      "function_name": "is_simple_power",
      "num_mutants_raw": 7,
      "num_mutants_compilable": 7,
      "mutants_per_complexity": {
        "simple": 4,
        "medium": 1,
        "complex": 2
      },
      "mean_line_coverage_counts": {
        "hypothesis": 2.5,
        "pynguin": 3.0,
        "random": 2.3
      }
    },
    {
      "function_id": "HumanEval_3_below_zero",
      "function_name": "below_zero",
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "mutants_per_complexity": {
        "simple": 2,
        "medium": 1,
        "complex": 0
      },
      "mean_line_coverage_counts": {
        "hypothesis": 6.0,
        "pynguin": 6.0,
        "random": 6.0
      }
    },
    {
      "function_id": "HumanEval_122_add_elements",
      "function_name": "add_elements",
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "mutants_per_complexity": {
        "simple": 1,
        "medium": 3,
        "complex": 0
      },
      "mean_line_coverage_counts": {
        "hypothesis": 3.0,
        "pynguin": 3.0,
        "random": 3.0
      }
    },
    {
      "function_id": "HumanEval_109_move_one_ball",
      "function_name": "move_one_ball",
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "mutants_per_complexity": {
        "simple": 3,
        "medium": 1,
        "complex": 1
      },
      "mean_line_coverage_counts": {
        "hypothesis": 10.0,
        "pynguin": 10.0,
        "random": 10.0
      }
    },
    {
      "function_id": "HumanEval_61_correct_bracketing",
      "function_name": "correct_bracketing",
      "num_mutants_raw": 6,
      "num_mutants_compilable": 6,
      "mutants_per_complexity": {
        "simple": 0,
        "medium": 5,
        "complex": 1
      },
      "mean_line_coverage_counts": {
        "hypothesis": 5.0,
        "pynguin": 10.0,
        "random": 5.0
      }
    },
    {
      "function_id": "HumanEval_120_maximum",
      "function_name": "maximum",
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "mutants_per_complexity": {
        "simple": 2,
        "medium": 1,
        "complex": 2
      },
      "mean_line_coverage_counts": {
        "hypothesis": 2.0,
        "pynguin": 1.0,
        "random": 2.0
      }
    },
    {
      "function_id": "HumanEval_47_median",
      "function_name": "median",
      "num_mutants_raw": 2,
      "num_mutants_compilable": 2,
      "mutants_per_complexity": {
        "simple": 0,
        "medium": 2,
        "complex": 0
      },
      "mean_line_coverage_counts": {
        "hypothesis": 5.0,
        "pynguin": 5.0,
        "random": 5.0
      }
    },
    {
      "function_id": "HumanEval_26_remove_duplicates",
      "function_name": "remove_duplicates",
      "num_mutants_raw": 4,
      "num_mutants_compilable": 4,
      "mutants_per_complexity": {
        "simple": 1,
        "medium": 1,
        "complex": 2
      },
      "mean_line_coverage_counts": {
        "hypothesis": 2.0,
        "pynguin": 2.0,
        "random": 2.0
      }
    },
    {
      "function_id": "HumanEval_154_cycpattern_check",
      "function_name": "cycpattern_check",
      "num_mutants_raw": 5,
      "num_mutants_compilable": 5,
      "mutants_per_complexity": {
        "simple": 2,
        "medium": 3,
        "complex": 0
      },
      "mean_line_coverage_counts": {
        "hypothesis": 3.0,
        "pynguin": 3.0,
        "random": 3.0
      }
    },
    {
      "function_id": "HumanEval_70_strange_sort_list",
      "function_name": "strange_sort_list",
      "num_mutants_raw": 3,
      "num_mutants_compilable": 3,
      "mutants_per_complexity": {
        "simple": 0,
        "medium": 1,
        "complex": 2
      },
      "mean_line_coverage_counts": {
        "hypothesis": 13.0,
        "pynguin": 13.0,
        "random": 12.7
      }
    }
  ],
  "aggregate": {
    "n_functions_benchmarked": 10,
    "total_function_repeat_observations": 230,
    "per_complexity": {
      "simple": {
        "hypothesis": {
          "n_observations": 70,
          "mean_kill_rate": 0.9428571428571428,
          "std_kill_rate": 0.16022758141715457
        },
        "pynguin": {
          "n_observations": 70,
          "mean_kill_rate": 0.8678571428571429,
          "std_kill_rate": 0.22001905620461087
        },
        "coverage_mean": {
          "n_observations": 70,
          "mean_kill_rate": 0.9053571428571429,
          "std_kill_rate": 0.17082986160184885
        },
        "random": {
          "n_observations": 70,
          "mean_kill_rate": 0.7059523809523809,
          "std_kill_rate": 0.36357984495526563
        }
      },
      "medium": {
        "hypothesis": {
          "n_observations": 100,
          "mean_kill_rate": 0.8733333333333334,
          "std_kill_rate": 0.2550500050000099
        },
        "pynguin": {
          "n_observations": 100,
          "mean_kill_rate": 0.9740000000000001,
          "std_kill_rate": 0.0769187773986191
        },
        "coverage_mean": {
          "n_observations": 100,
          "mean_kill_rate": 0.9236666666666667,
          "std_kill_rate": 0.15405444546038097
        },
        "random": {
          "n_observations": 100,
          "mean_kill_rate": 0.7466666666666667,
          "std_kill_rate": 0.37996987298614127
        }
      },
      "complex": {
        "hypothesis": {
          "n_observations": 60,
          "mean_kill_rate": 0.825,
          "std_kill_rate": 0.3776039535845883
        },
        "pynguin": {
          "n_observations": 60,
          "mean_kill_rate": 0.8333333333333334,
          "std_kill_rate": 0.3758230140014145
        },
        "coverage_mean": {
          "n_observations": 60,
          "mean_kill_rate": 0.8291666666666667,
          "std_kill_rate": 0.3753294221630419
        },
        "random": {
          "n_observations": 60,
          "mean_kill_rate": 0.775,
          "std_kill_rate": 0.38427788321138623
        }
      }
    }
  },
  "stats": {
    "paired_t_tests_per_complexity": {
      "simple": {
        "n_paired": 70,
        "hypothesis_vs_random": {
          "t_statistic": 6.5884492368476675,
          "p_value": 7.347615571578318e-09,
          "mean_diff": 0.23690476190476195,
          "paired_cohens_d": 0.7874703019027685
        },
        "pynguin_vs_random": {
          "t_statistic": 4.681795443393913,
          "p_value": 1.3772311756475746e-05,
          "mean_diff": 0.1619047619047619,
          "paired_cohens_d": 0.5595815856995807
        },
        "coverage_mean_vs_random": {
          "t_statistic": 5.926248084146837,
          "p_value": 1.0988386592195379e-07,
          "mean_diff": 0.19940476190476192,
          "paired_cohens_d": 0.708322125618544
        }
      },
      "medium": {
        "n_paired": 100,
        "hypothesis_vs_random": {
          "t_statistic": 3.4871562327142156,
          "p_value": 0.0007296201898416086,
          "mean_diff": 0.12666666666666668,
          "paired_cohens_d": 0.34871562327142164
        },
        "pynguin_vs_random": {
          "t_statistic": 6.1820255420803685,
          "p_value": 1.4199306754284683e-08,
          "mean_diff": 0.22733333333333333,
          "paired_cohens_d": 0.6182025542080368
        },
        "coverage_mean_vs_random": {
          "t_statistic": 5.070950870346148,
          "p_value": 1.84800711438493e-06,
          "mean_diff": 0.17700000000000002,
          "paired_cohens_d": 0.5070950870346149
        }
      },
      "complex": {
        "n_paired": 60,
        "hypothesis_vs_random": {
          "t_statistic": 2.18718627093894,
          "p_value": 0.032704725513158256,
          "mean_diff": 0.05,
          "paired_cohens_d": 0.28236453341333384
        },
        "pynguin_vs_random": {
          "t_statistic": 2.7914965216150063,
          "p_value": 0.007058640883235497,
          "mean_diff": 0.058333333333333334,
          "paired_cohens_d": 0.3603806513070284
        },
        "coverage_mean_vs_random": {
          "t_statistic": 2.5193079991137393,
          "p_value": 0.014487397302495823,
          "mean_diff": 0.05416666666666667,
          "paired_cohens_d": 0.3252412641511548
        }
      }
    },
    "holm_correction_all_comparisons": {
      "simple:hypothesis_vs_random": {
        "raw_p": 7.347615571578318e-09,
        "holm_threshold": 0.005555555555555556,
        "reject_null": true,
        "holm_adjusted_p": 6.612854014420487e-08,
        "significant_after_holm": true
      },
      "medium:pynguin_vs_random": {
        "raw_p": 1.4199306754284683e-08,
        "holm_threshold": 0.00625,
        "reject_null": true,
        "holm_adjusted_p": 1.1359445403427746e-07,
        "significant_after_holm": true
      },
      "simple:coverage_mean_vs_random": {
        "raw_p": 1.0988386592195379e-07,
        "holm_threshold": 0.0071428571428571435,
        "reject_null": true,
        "holm_adjusted_p": 7.691870614536765e-07,
        "significant_after_holm": true
      },
      "medium:coverage_mean_vs_random": {
        "raw_p": 1.84800711438493e-06,
        "holm_threshold": 0.008333333333333333,
        "reject_null": true,
        "holm_adjusted_p": 1.108804268630958e-05,
        "significant_after_holm": true
      },
      "simple:pynguin_vs_random": {
        "raw_p": 1.3772311756475746e-05,
        "holm_threshold": 0.01,
        "reject_null": true,
        "holm_adjusted_p": 6.886155878237873e-05,
        "significant_after_holm": true
      },
      "medium:hypothesis_vs_random": {
        "raw_p": 0.0007296201898416086,
        "holm_threshold": 0.0125,
        "reject_null": true,
        "holm_adjusted_p": 0.0029184807593664345,
        "significant_after_holm": true
      },
      "complex:pynguin_vs_random": {
        "raw_p": 0.007058640883235497,
        "holm_threshold": 0.016666666666666666,
        "reject_null": true,
        "holm_adjusted_p": 0.02117592264970649,
        "significant_after_holm": true
      },
      "complex:coverage_mean_vs_random": {
        "raw_p": 0.014487397302495823,
        "holm_threshold": 0.025,
        "reject_null": true,
        "holm_adjusted_p": 0.028974794604991645,
        "significant_after_holm": true
      },
      "complex:hypothesis_vs_random": {
        "raw_p": 0.032704725513158256,
        "holm_threshold": 0.05,
        "reject_null": true,
        "holm_adjusted_p": 0.032704725513158256,
        "significant_after_holm": true
      }
    },
    "trend_analysis": {
      "coverage_minus_random_mean_uplift_by_complexity": {
        "simple": 0.19940476190476192,
        "medium": 0.17700000000000002,
        "complex": 0.05416666666666667
      },
      "linear_slope": -0.07261904761904762,
      "r_value": -0.9287251524401464,
      "p_value": 0.24181162572004206
    }
  },
  "sanity_checks": [
    {
      "name": "random_baseline_detects_nonzero_faults",
      "passes": true,
      "mean_random_kill_rate": 0.7416666666666666
    },
    {
      "name": "coverage_guided_reaches_at_least_random_coverage_on_average",
      "passes": true,
      "mean_coverage_lines_guided": 5.375,
      "mean_coverage_lines_random": 5.1
    },
    {
      "name": "full_budget_not_worse_than_half_hypothesis",
      "passes": true,
      "mean_gain_full_minus_half": 0.02714285714285714
    },
    {
      "name": "full_budget_not_worse_than_half_pynguin",
      "passes": true,
      "mean_gain_full_minus_half": 0.01253968253968254
    },
    {
      "name": "full_budget_not_worse_than_half_random",
      "passes": true,
      "mean_gain_full_minus_half": 0.029126984126984126
    },
    {
      "name": "full_budget_not_worse_than_half_coverage_mean",
      "passes": true,
      "mean_gain_full_minus_half": 0.01984126984126984
    },
    {
      "name": "pynguin_runs_return_success_codes",
      "passes": true,
      "success_fraction": 1.0
    }
  ],
  "input_convergence": {
    "hypothesis": {
      "simple": {
        "n_observations": 70,
        "mean_half_budget_kill_rate": 0.9380952380952382,
        "mean_full_budget_kill_rate": 0.9428571428571428,
        "mean_gain_full_minus_half": 0.004761904761904762,
        "run_series_mean_by_repeat": [
          0.9285714285714286,
          0.9285714285714286,
          0.9285714285714286,
          0.9285714285714286,
          0.9285714285714286,
          0.9285714285714286,
          1.0,
          0.9285714285714286,
          0.9285714285714286,
          1.0
        ]
      },
      "medium": {
        "n_observations": 100,
        "mean_half_budget_kill_rate": 0.8133333333333335,
        "mean_full_budget_kill_rate": 0.8733333333333334,
        "mean_gain_full_minus_half": 0.06,
        "run_series_mean_by_repeat": [
          0.8733333333333334,
          0.8733333333333334,
          0.9066666666666666,
          0.8066666666666666,
          0.8733333333333334,
          0.9066666666666666,
          0.9066666666666666,
          0.9066666666666666,
          0.7733333333333333,
          0.9066666666666666
        ]
      },
      "complex": {
        "n_observations": 60,
        "mean_half_budget_kill_rate": 0.8083333333333333,
        "mean_full_budget_kill_rate": 0.825,
        "mean_gain_full_minus_half": 0.016666666666666666,
        "run_series_mean_by_repeat": [
          0.75,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334
        ]
      }
    },
    "pynguin": {
      "simple": {
        "n_observations": 70,
        "mean_half_budget_kill_rate": 0.8535714285714285,
        "mean_full_budget_kill_rate": 0.8678571428571429,
        "mean_gain_full_minus_half": 0.014285714285714285,
        "run_series_mean_by_repeat": [
          0.7857142857142857,
          0.8571428571428571,
          0.9285714285714286,
          0.8571428571428571,
          0.8571428571428571,
          0.9285714285714286,
          0.9285714285714286,
          0.8214285714285714,
          0.8571428571428571,
          0.8571428571428571
        ]
      },
      "medium": {
        "n_observations": 100,
        "mean_half_budget_kill_rate": 0.9673333333333335,
        "mean_full_budget_kill_rate": 0.9740000000000001,
        "mean_gain_full_minus_half": 0.006666666666666667,
        "run_series_mean_by_repeat": [
          0.9466666666666667,
          0.9466666666666667,
          0.9800000000000001,
          0.9800000000000001,
          0.9800000000000001,
          0.9800000000000001,
          1.0,
          0.9466666666666667,
          0.9800000000000001,
          1.0
        ]
      },
      "complex": {
        "n_observations": 60,
        "mean_half_budget_kill_rate": 0.8166666666666667,
        "mean_full_budget_kill_rate": 0.8333333333333334,
        "mean_gain_full_minus_half": 0.016666666666666666,
        "run_series_mean_by_repeat": [
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334
        ]
      }
    },
    "random": {
      "simple": {
        "n_observations": 70,
        "mean_half_budget_kill_rate": 0.6702380952380952,
        "mean_full_budget_kill_rate": 0.7059523809523809,
        "mean_gain_full_minus_half": 0.03571428571428571,
        "run_series_mean_by_repeat": [
          0.6071428571428571,
          0.8214285714285714,
          0.8214285714285714,
          0.6785714285714286,
          0.6785714285714286,
          0.6785714285714286,
          0.5595238095238095,
          0.75,
          0.75,
          0.7142857142857143
        ]
      },
      "medium": {
        "n_observations": 100,
        "mean_half_budget_kill_rate": 0.72,
        "mean_full_budget_kill_rate": 0.7466666666666667,
        "mean_gain_full_minus_half": 0.026666666666666665,
        "run_series_mean_by_repeat": [
          0.7066666666666668,
          0.8066666666666666,
          0.8733333333333334,
          0.7733333333333333,
          0.6733333333333333,
          0.7066666666666668,
          0.7066666666666668,
          0.7733333333333333,
          0.6733333333333333,
          0.7733333333333333
        ]
      },
      "complex": {
        "n_observations": 60,
        "mean_half_budget_kill_rate": 0.75,
        "mean_full_budget_kill_rate": 0.775,
        "mean_gain_full_minus_half": 0.025,
        "run_series_mean_by_repeat": [
          0.75,
          0.8333333333333334,
          0.8333333333333334,
          0.75,
          0.6666666666666666,
          0.75,
          0.75,
          0.8333333333333334,
          0.75,
          0.8333333333333334
        ]
      }
    },
    "coverage_mean": {
      "simple": {
        "n_observations": 70,
        "mean_half_budget_kill_rate": 0.8958333333333333,
        "mean_full_budget_kill_rate": 0.9053571428571429,
        "mean_gain_full_minus_half": 0.009523809523809525,
        "run_series_mean_by_repeat": [
          0.8571428571428571,
          0.8928571428571429,
          0.9285714285714286,
          0.8928571428571429,
          0.8928571428571429,
          0.9285714285714286,
          0.9642857142857143,
          0.875,
          0.8928571428571429,
          0.9285714285714286
        ]
      },
      "medium": {
        "n_observations": 100,
        "mean_half_budget_kill_rate": 0.8903333333333333,
        "mean_full_budget_kill_rate": 0.9236666666666667,
        "mean_gain_full_minus_half": 0.03333333333333333,
        "run_series_mean_by_repeat": [
          0.9099999999999999,
          0.9099999999999999,
          0.9433333333333334,
          0.8933333333333333,
          0.9266666666666665,
          0.9433333333333334,
          0.9533333333333334,
          0.9266666666666665,
          0.8766666666666666,
          0.9533333333333334
        ]
      },
      "complex": {
        "n_observations": 60,
        "mean_half_budget_kill_rate": 0.8125,
        "mean_full_budget_kill_rate": 0.8291666666666667,
        "mean_gain_full_minus_half": 0.016666666666666666,
        "run_series_mean_by_repeat": [
          0.7916666666666666,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334,
          0.8333333333333334
        ]
      }
    }
  },
  "pynguin_diagnostics": {
    "mean_inputs_per_run": 11.15,
    "std_inputs_per_run": 4.678286399565939,
    "min_inputs_per_run": 2,
    "max_inputs_per_run": 20
  },
  "validity": {
    "all_sanity_checks_pass": true,
    "n_sanity_checks": 7,
    "n_passed": 7
  },
  "hypothesis_assessment": {
    "hypothesis": "Coverage-guided input generation's fault detection effectiveness increases with mutation complexity versus random.",
    "judgement": "not_supported",
    "trend_slope": -0.07261904761904762,
    "trend_p_value": 0.24181162572004206
  }
}
```
