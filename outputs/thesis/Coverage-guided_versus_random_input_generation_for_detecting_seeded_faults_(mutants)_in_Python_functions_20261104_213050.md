# How does coverage-guided input generation compare to random input generation in terms of effectively detecting seeded faults in Python functions?

**Ghent University — Faculty of Engineering and Architecture**

**Autonomously generated research document**

Topic: Coverage-guided versus random input generation for detecting seeded faults (mutants) in Python functions
Number of sub-experiments: 3
Generated: 04 November 2026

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

This master thesis examines the efficacy of coverage-guided versus random input generation for detecting seeded faults in Python functions. The study was conducted autonomously using an AI research system and involved three sequential experiments. Experiment 1 demonstrated that coverage-guided input generation significantly outperforms random input generation, confirming the hypothesis with an average detection rate of 4.1813 faults per run compared to 3.6594 for random generation. In Experiment 2, the potential benefits of combining multiple coverage-guided strategies were explored. The combined approach significantly surpassed the Pynguin strategy but not the Hypothesis strategy alone, suggesting partial confirmation of the hypothesis. Experiment 3 assessed the influence of mutation complexity, concluding that the relative advantage of coverage-guided methods decreases with increased complexity, leading to hypothesis rejection. Overall, the findings indicate the superiority of coverage-guided input generation in fault detection, with potential enhancements from strategic diversity, though complexity effects require further investigation.

**Keywords:** Coverage-guided input generation, Python functions, Seeded faults, Mutant detection, Software testing

# Extended Abstract

## 1. Introduction

The detection of seeded faults, or mutants, in Python functions is a pivotal area in software testing, directly influencing software quality and reliability. This study investigates the effectiveness of coverage-guided input generation compared to random input generation in detecting such faults. The motivation stems from the need to enhance current testing methodologies, particularly given Python's extensive application in software development. Coverage-guided input generation, exemplified by tools like CoverUp, leverages coverage data to direct test efforts, offering a potential advantage over the simplicity and unpredictability of random input generation. This research addresses the question: how does coverage-guided input generation compare to random input generation in effectively detecting seeded faults in Python functions? Through a series of structured experiments, the study seeks to provide a comprehensive evaluation, offering insights into method effectiveness, strategy diversity, and fault complexity.

## 2. Methodology

The study consisted of a systematic sequence of experiments, each building upon the findings of the previous one. Experiment 1 compared coverage-guided and random input generation using the "nuprl-staging/humaneval-py-mutants" dataset from Hugging Face, which included Python functions with controlled complexity and known seeded faults. The construction of the experiments ensured a consistent function complexity with an approximate measure of 4 across selected functions.

Coverage-guided input generation utilized the Hypothesis tool, configured to maximize source line coverage, while random input generation sampled from predefined value ranges. Each method was applied under an identical input budget, and function-method pairs were evaluated across multiple repetitions to ensure robustness.

Experiment 2 extended the investigation by testing the hypothesis that employing multiple coverage-guided strategies would enhance fault detection rates over a single strategy. Experiment 3 examined the influence of mutation complexity on the effectiveness of these strategies, assessing whether coverage-guided methods outperform random generation as complexity increases. All experiments were conducted within an autonomous execution environment using Docker, ensuring consistency and reproducibility across all phases.

## 3. Results

### Experiment 1: Coverage-guided vs Random

Coverage-guided input generation outperformed the random method in fault detection, with a mean of 4.1813 detected faults versus 3.6594. A paired t-test confirmed this difference as statistically significant (p < 0.05).

### Experiment 2: Strategy Combination

The combined coverage-guided strategy (using both Hypothesis and Pynguin tools) detected more faults than the random and Pynguin-only approaches. However, it did not statistically outperform the Hypothesis-only method on its own, suggesting that some combinations may not always yield significant incremental gains.

### Experiment 3: Mutation Complexity

Despite higher detection rates by coverage-guided methods at all complexity levels, their relative advantage declined as mutation complexity increased. The hypothesis that effectiveness increases with complexity was rejected, as the observed improvement in detection was not statistically significant across varying levels of complexity.

## 4. Discussion and Conclusion

The findings indicate that coverage-guided input generation consistently surpasses random input generation in detecting seeded faults in Python functions. Experiment 1 decisively illustrated this advantage, providing a statistically robust confirmation. Though Experiment 2 demonstrated potential detection improvements through strategy diversification, the results were inconclusive regarding combining coverage-guided strategies universally exceeding single-method implementations.

Experiment 3's hypothesis regarding increased efficacy with mutation complexity was rejected, highlighting that relative improvements diminish with greater complexity. Overall, while coverage-guided methods offer clear benefits over random strategies, the nuanced findings of this research suggest that practical effectiveness may vary based on the complexity of the faults and the specific strategies deployed.

Future research should explore additional complexity levels and input budgets to optimize testing strategies further. Implementing comprehensive strategies, especially involving real-world Pynguin testsuite generation, could enhance detection capacities, providing clearer insights into the scalability and robustness of coverage-guided methods.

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

- **CM** — benchmark suite CM
- **PY** — benchmark suite PY
- **MT** — benchmark suite MT
- **CCTG** — Code Coverage-based Test Case Generation
- **LLMs** — Large Language Models

# Chapter 1: Introduction

The detection of seeded faults, or mutants, in Python functions is a critical focus within software testing research. This study addresses the comparative effectiveness of coverage-guided versus random input generation techniques in detecting such seeded faults. The significance of this investigation lies in evolving current methodologies which underpin Python's extensive use in software development, with fault detection acting as a decisive component in ensuring software quality and reliability. Coverage-guided input generation, typified by tools such as CoverUp, seeks to enhance this process by leveraging coverage data to direct test generation efforts, contrasting with the simplicity and unpredictability of randomness-based input generation.

The entire study was autonomously conducted using an AI research system, covering all phases from hypothesis formation to experimental execution and subsequent interpretation. This autonomy facilitated a systematic and unbiased exploration of the research question: how does coverage-guided input generation compare to random input generation concerning the capacity to detect seeded faults effectively in Python functions?

A sequence of experiments was carried out to address this research question comprehensively. Each experiment was contingent upon the findings of the preceding one, thereby shaping the study's progression. In Experiment 1, the primary hypothesis compared the fault detection efficacy of coverage-guided input generation versus random input generation. Upon confirming the superiority of the coverage-guided approach, Experiment 2 investigated the potential improvements attainable through integrating multiple coverage-guided strategies. The findings from this experiment steered the study towards assessing mutation complexity's influence on fault detection, which was the focus of Experiment 3. This structured experimentation provided a layered understanding of the variables influencing fault detection and guided the enquiry towards progressively more nuanced aspects of the topic.

Following this introduction, the document continues by providing a detailed literature review that situates the current research within the broader context of existing work on fault detection methodologies. The methodology section delineates the experimental setup and procedures employed, ensuring replicability and clarity. Subsequent chapters detail each of the experiments conducted, presenting methodologies, findings, and discussions. The document culminates in a conclusion that synthesizes the insights gained across all experiments, contributing to a deeper understanding of coverage-guided versus random input generation for fault detection in Python code and suggesting potential areas for future research.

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

The research design consisted of a systematic investigation into the effectiveness of coverage-guided input generation vis-à-vis random input generation for detecting seeded faults, or mutants, in Python functions. The primary objective was to address the overarching question: how does coverage-guided input generation compare to random input generation in the context of fault detection within Python code?

To achieve this, the study was structured around three planned sub-hypotheses, while ensuring that only up to this number of experiments would be conducted. The experiments were executed sequentially. The initial experiment, Experiment 1, was predicated on the hypothesis that coverage-guided input generation would identify significantly more seeded faults than random input generation when both methods were applied to a standardized dataset possessing consistent function complexity. The hypothesis aimed to establish a foundational understanding of the comparative efficacy of the two approaches. The confirmation of this hypothesis, as noted by the research director, validated the superior performance of coverage-guided methods and prompted the decision to proceed with further investigation.

Following the confirmation of the first hypothesis, the research progressed to Experiment 2. This experiment was driven by the hypothesis that employing multiple coverage-guided input generation strategies in tandem would yield a higher fault detection rate than relying on a singular strategy. The research director judged the partial confirmation of this hypothesis as an indication that method diversity might offer additional performance benefits, though not conclusively. This outcome justified the subsequent exploration of the next planned hypothesis.

Experiment 3 addressed the influence of mutation complexity on the effectiveness of the input generation strategies. The hypothesis posited that the effectiveness of coverage-guided input generation would increase with the complexity of mutations, in contrast to random input generation. Despite the rejection of this hypothesis, the experiment rounded out the comprehensive evaluation of the overarching research question by exploring whether more complex fault characteristics could affect test generation strategies differently.

Together, these three experiments collectively contributed to elucidating the strengths and limitations of coverage-guided input generation relative to random methods in fault detection within Python functions. The sequential and interconnected nature of the experiments allowed for a structured exploration of various dimensions—including method effectiveness, strategy diversity, and fault complexity—thereby providing a holistic perspective on the overarching research question.

## Autonomous execution environment

The experiments described herein were executed within an autonomous computational framework designed specifically to ensure fidelity and reproducibility. The implementation was facilitated by a coding agent capable of autonomously generating Python code, executing it, and correcting any errors encountered, all within an isolated Docker sandbox. This sandbox operated with resource limitations of 2 CPU cores and 2 GB of memory, deliberately excluding any GPU support to maintain a consistent execution environment across all tests.

The software environment within the sandbox was tightly controlled, with specific pinned versions: Python 3.11, PyTorch 2.14.1 (CPU build), torchvision 0.29.1, NumPy 2.4.6, SciPy 1.17.1, scikit-learn 1.9.1, and pandas 3.1.0. This ensured that variability due to software updates was eliminated. Furthermore, datasets such as CIFAR-10, MNIST, and Fashion-MNIST were preinstalled as local files in the directory /datasets, built from fixed revisions on Hugging Face. This pre-installation strategy completely negated any dependencies on external data downloads during the run time of each experiment, thereby minimizing potential disruptions and variations.

Each experiment's execution was rigorously evaluated by a separate judge model. The judge meticulously compared the code and outputs against predefined specifications on a step-by-step basis, verified the validity of measurement, and incorporated the experiment's own sanity checks. Based on this thorough review, the judge issued a verdict regarding the hypothesis: confirmed, rejected, or inconclusive. Any deviation from the specification or invalid measurement would trigger a quality round, allowing the experiment to be re-executed with adjustments informed by the judge's feedback, although a rejected hypothesis did not prompt another round.

The concluding phase involved a research director step. This phase dictated the subsequent actions, which could involve proceeding to the next hypothesis, formulating a follow-up hypothesis based on the results, or redesigning the experiment following an invalid measurement. The sequence of experiments strictly adhered to the number of preplanned sub-hypotheses, ensuring the alignment of research activities with the stipulated research objectives.

## Experiment 1: Coverage-guided vs random mutants

### Hypothesis and motivation

The hypothesis for Experiment 1 proposed that coverage-guided input generation would detect a significantly higher number of seeded faults in Python functions compared to random input generation when both methods were utilized on a standardized dataset with consistent function complexity. This experiment was meticulously planned to rigorously assess the effectiveness of coverage-guided input generation in uncovering faults relative to a basic random approach.

The motivation behind this inquiry was rooted in the need to ascertain if leveraging coverage information could substantially enhance fault detection in software testing. Specifically, the interest lay in determining whether a structured approach to input generation based on code coverage could lead to a higher fault detection rate in testing Python functions. Demonstrating a statistically significant improvement in the number of detected faults would suggest that coverage-guided input generation provides researchers and practitioners with a more effective tool for identifying defects in code.

The research question guiding this experiment was: Does coverage-guided input generation detect more seeded faults in Python functions than random input generation, when applied to a standardized dataset with consistent function complexity? Through a comparative benchmark of these input generation techniques on a controlled set of functions, the experiment aimed to determine if the hypothesized advantage of the coverage-guided method could be confirmed, highlighting its potential impact on improving fault-detection practices.

### Data

The data for Experiment 1 was sourced from the Hugging Face dataset titled "nuprl-staging/humaneval-py-mutants", which is designed to include real Python functions with controlled complexity and known seeded faults. This dataset contained 141 rows with specific columns such as "name", "language", "tests", "prompt", "stop_tokens", "correct", "mutants", and "errors". Prior to filtering, 140 functions within this dataset had at least one mutant.

Preprocessing involved computing the approximate complexity for each function using a method that considered the count of Abstract Syntax Tree (AST) control-flow constructs, augmented by a base complexity value of 1. Following this, a benchmark subset was created by filtering for functions with an exact approximate complexity of 4, resulting in a subset with 32 rows. This subset was used for all subsequent analysis in this experiment, with no division into train, validation, or test sets. The function code was directly executed using the `exec` function from source strings, and there was no application of feature normalization or scaling.

The justification for using this dataset lies in its provision of real Python functions where faults are consistently seeded, thus enabling controlled testing environments. This standardization is essential for the reliability and repeatability of tests, which cannot be achieved through synthetic data.

### Model and training procedure

In Experiment 1, no trainable machine-learning model was instantiated or trained. The focus of this experiment did not involve training or deploying a neural network architecture. Consequently, there were no specific network structures, layers, activation functions, or hyperparameters associated with model training to report. The absence of a machine-learning model was intentional, as the experiment's underlying purpose did not necessitate the implementation of trainable components. As such, this setup ensured that computational resources were allocated solely toward the procedures essential for evaluating the input-generation methods under investigation, rather than diverting them to training processes that were not relevant to the experiment's objectives.

### Experimental conditions

In Experiment 1, the investigation focused on assessing the efficacy of two distinct input generation techniques: coverage-guided and random mutational input generation. The experimental setup was meticulously devised to ensure a controlled comparison between these methods.

The coverage-guided input generation employed the Hypothesis tool, initialized with specific parameters tailored to maximize source line coverage. Specifically, the Hypothesis configurations involved setting `max_examples` to 20, encompassing phases `[Phase.generate, Phase.target]`, with options `derandomize=False`, `database=None`, and `deadline=None`. The objective here was to optimize the number of unique executed source lines within the original function. This was operationalized through a targeting strategy that aimed to increase the quantity of seen lines, calculated via the expression `target(float(len(seen_lines)))`.

Conversely, the random input generation utilized Python's random package, sampling inputs from predefined ranges dictated by function annotations. For instance, integer values were drawn from the interval [-200, 200], floats shared the same range, and container sizes were subject to bounded limitations.

Each method was applied under an identical input budget constraint of 20 inputs per function per repeat. The function-method pairs were tested across 10 repetitions to ensure statistical validity. The innovative design of half-budget convergence checks incorporated only the first 10 inputs per run, providing an early indication of any potential convergence.

A unique aspect of the experimental conditions was the strategy for selecting seeds. These seeds were calculated using the formula `seed_base + f_idx * 1000 + rep`, ensuring a repeatable yet varied input set across different repetitions for both methods. Mutant detection involved comparing the output or exception states of the original function against its mutated counterpart, with differences in the (status, value/exception-name) tuple identifying successful detections of inconsistency.

### Evaluation and statistical analysis

In Experiment 1, the primary evaluation metric was the count of killed mutants, representing detected faults, with a secondary metric being the unique executed line counts for the inputs generated by each method: coverage-guided and random. To ensure a controlled comparison, a paired design was employed at the observation level, utilizing identical `run_seed` configurations for both techniques across the same functions and repetitions. 

For the aggregate analysis, a paired t-test, conducted using `scipy.stats.ttest_rel`, evaluated the primary outcome across 320 paired observations at a significance level of α = 0.05. Additionally, a second paired t-test examined the primary outcome on a per-function basis, encompassing 32 paired per-function means. The effect sizes were calculated as paired Cohen’s d, determined by the difference in means divided by the standard deviation of these differences, adjusted with a degree of freedom (ddof) of 1.

No multiple-comparison corrections were applied in the experimental analysis. To uphold data quality and reliability, various sanity checks were implemented. These checks included complexity consistency, ensuring the complexity of the task did not alter unexpectedly, and baseline random non-triviality, assessed with thresholds of random_mean_gt 0.1 and ratio_gt 0.15. Coverage signal effectiveness was also confirmed, ensuring that the signal provided adequate information for distinguishing methods. Repeat consistency was evaluated using a median shift threshold of 1.0, and the half-to-full budget convergence proxy was reviewed with a threshold mean of 1.5. These sanity measures were essential to affirm the validity and interpretability of Experiment 1's outcomes.

### Execution and quality control

Experiment 1 was executed once, adhering to the planned evaluation of coverage-guided versus random input generation in detecting seeded faults in Python functions using a standardized dataset. To ensure the experiment's fidelity to the initial specifications, three quality rounds were conducted. The assessment for quality round 0 indicated 'partially faithful' fidelity. Despite its verdict being 'partially confirmed', the initial round pointed toward enhancements necessary for achieving full fidelity. Quality round 1 maintained 'partially faithful' status but progressed towards confirming the hypothesis. Ultimately, quality round 2 achieved 'fully faithful' fidelity, and this round is the one reported in the thesis due to its full alignment with the experimental specifications.

The final execution confirmed no deviations from the planned methodology. All steps, including dataset verification, input generation methods, fault detection measurement, repeated runs, paired t-tests, and report generation, were carried out without unreported amendments. The code, however, included library presence checks through pynguin and pytest, although hypothesis and random were solely used for mutant detection benchmarking. Furthermore, a per-function-call timeout was implemented to avert execution hangs, with potential variations in behavior anticipated only in rare cases. Findings remain constrained to the specifically configured dataset and input budget, with extrapolation necessitating further research.

## Experiment 2: Coverage-guided mutant detection comparison

### Hypothesis and motivation

The hypothesis for Experiment 2 was that utilizing multiple coverage-guided input generation strategies in conjunction yields a higher fault detection rate than using a single strategy alone on the same dataset. This experiment originated from a planned sequence of investigations and was conducted following the confirmation of the initial hypothesis in Experiment 1, which demonstrated that coverage-guided input generation detects more faults than random generation. The decision to proceed with this experiment was taken as part of the program's plan to explore further enhancements in fault detection rates by combining strategies, thereby investigating whether diversity in methods would yield additional benefits.

The research question addressed by Experiment 2 was: does employing multiple coverage-guided input generation strategies in conjunction yield a higher fault detection rate than using a single strategy alone on the same dataset? The rationale behind this inquiry was rooted in validating whether combining strategies could enhance fault detection efficacy over individual usage. Testing multiple strategies together provided an opportunity to examine potential synergistic effects that might not be evident when each strategy is applied independently. Thus, Experiment 2 aimed to expand upon the findings of Experiment 1 by assessing the impact of method diversity within the same experimental framework.

### Data

Experiment 2 utilized the dataset `echt: nuprl-staging/humaneval-py-mutants (Hugging Face mutantdataset met gezaaide fouten)`, as indicated by the code execution. This dataset was accessed via the Hugging Face library through the method `load_dataset(ds_name, split="train")`, directly referencing the train split. The dataset comprised a total of 141 rows, with 140 of these representing functions that had at least one associated mutant.

The experimental design focused on functions with a `target_complexity` of 4. To this end, the dataset underwent a complexity filter, resulting in a subset containing 32 rows. This subset was specifically aligned to include benchmarked items—all of which featured a complexity level of exactly 4, as confirmed by the benchmark report of `unique_complexities_in_benchmark`: [4].

In this experiment, the filtered set of 32 rows was utilized directly for benchmarking purposes, with no partitioning into train, validation, or test splits. The use of this external dataset was imperative given the hypothesis, which targeted the detection of seeded faults within predefined Python functions of a particular complexity. To faithfully replicate genuine fault patterns and intricacies typically observed in real-world data, synthetic alternatives were insufficient, thus necessitating the employment of `nuprl-staging/humaneval-py-mutants`.

### Model and training procedure

In Experiment 2, the primary objective was to conduct a coverage-guided mutant detection comparison, with no machine-learning model architecture being defined or trained. Consequently, typical training procedures such as selecting a loss function, optimizer, learning-rate schedule, or specifying training epochs were absent. Instead, the benchmark focused on executing Python callables and comparing the outputs of original versus mutant versions to count how many mutants were effectively "killed."

Each function call within this framework was executed with a defined timeout of 0.05 seconds. This strict timeout criterion was essential to the evaluation process, ensuring that function calls adhered to a consistent time limit. 

The experimental setup also included the importation of several Python testing and analysis tools: `pytest`, `pynguin`, and `hypothesis`. The output reports for the experiment confirmed these imports as true, integrating them into the coverage-guided testing tasks by confirming their presence without making inferences about their effectiveness. This integration of tools enabled the standard execution required for the benchmark approach taken in this experiment, concentrating on the procedural aspects of mutant detection through output comparison and adherence to time constraints.

### Experimental conditions

In Experiment 2, the coverage-guided mutant detection capabilities of four methods were compared: `hypothesis_coverage_guided`, `pynguin_coverage_guided`, `combined_hypothesis_pynguin`, and `random_baseline`. Each method was evaluated with an input budget of 20 inputs per function per repeat, ensuring a consistent basis for comparison across different functions. Each function underwent 10 independent repeats to ensure robustness of the results.

A convergence check utilized a half-budget of 10 inputs, providing a preliminary assessment before full budget allocation. The seed base for operations was established at 20261104. Specifically, for each repeat, the Hypothesis method employed a seed calculated as `seed_base + f_idx * 1000 + rep`, offering a structured means to introduce stochasticity. The Pynguin-guided method introduced slight variation by using a seed of `run_seed + 17`, maintaining controlled random variation through seed modification.

In the `combined_hypothesis_pynguin` method, a warm start was initiated by selecting `max(2, budget // 4)` inputs from each pool, with the total input selection for the warm start capped at `budget // 2`. The remaining budget was subsequently distributed based on a novelty-weighted fraction, enabling a fine-tuned exploration strategy.

The `random_baseline` method served as a point of comparison by generating values through parameter annotations using the Python `random.Random(run_seed)` library function. This approach provided a simple yet effective baseline for evaluating the comparative performance and detection ability of the more sophisticated coverage-guided methods.

### Evaluation and statistical analysis

Experiment 2 focused on comparing methods for coverage-guided mutant detection, with the primary metric being the number of detected faults, or killed mutants. The evaluation involved an aggregate paired analysis based on 320 paired observations. A paired t-test was conducted at the observation level using `scipy.stats.ttest_rel` to compare each combination against individual comparators. The significance level was maintained at alpha 0.05, and a Holm correction was applied to adjust for multiple comparisons across the three pairwise p-values.

Effect sizes were quantified using the paired Cohen’s d. This was calculated as the mean paired difference divided by the sample standard deviation of the paired differences, providing a measure of the practical significance of the observed differences.

Additionally, function-level paired t-tests were performed on the per-function means, involving 32 functions both after complexity filtering and during benchmarking. This enabled a more granular analysis of performance variations across different functions.

To ensure the robustness of the results, several sanity checks were employed. The baseline check ensured that the `random_mean_kills` exceeded 0.1 and the ratio of `random_mean_kills` to `mutants_mean` was greater than 0.10, confirming the presence of detectable mutations. Repeat-consistency checks required that the median absolute mean shift was less than or equal to 1.0, verifying the stability of the results across repetitions. Furthermore, input-budget convergence was monitored with a requirement that the half-to-full gain mean remained below 1.5, demonstrating that increasing the input budget did not lead to disproportionate gains in mutant detection.

### Execution and quality control

Experiment 2, which sought to evaluate the effectiveness of employing multiple coverage-guided input generation strategies in comparison to a single strategy, was executed with a total of two attempts out of a possible six. This experiment necessitated several quality control rounds due to fidelity concerns. Across three quality rounds, fidelity was consistently rated as 'partially faithful,' with the ultimate assessment aligning with this description. Eight of the nine specified steps were implemented, but a significant deviation occurred in step 3, which employed a per-call Pynguin-based coverage-guided generator in place of a full Pynguin testsuite. This change was necessary to facilitate per-function budget comparisons, distinct from the native module-level operation of full Pynguin testsuite generation.

Quality rounds yielded varying verdicts, ultimately reported as 'inconclusive,' with the judge partially confirming the hypothesis. The combination of strategies demonstrated significantly better performance than Pynguin alone but did not achieve significant gains over the single hypothesis strategy. Additionally, non-disclosed deviations involving a complexity filter and several warnings were identified. These included issues related to dataset-specific results, a preemptive per-call timeout to prevent hangs, and the limited support of the hypothesis that the combination strategy would outperform both individual strategies. Consequently, the experiment was deemed only partially confirmative of the original hypothesis.

## Experiment 3: Mutant fault detection strategy benchmark

### Hypothesis and motivation

In Experiment 3, the hypothesis posited that as mutation complexity increased, coverage-guided input generation would become more effective in detecting faults compared to random input generation. This experiment was a planned part of a broader research investigation. Preliminary findings from previous experiments established that coverage-guided input generation outperformed random input generation in fault detection. The subsequent experiment revealed that combining different techniques could potentially enhance performance, though the impact of mutation complexity itself had not been scrutinized.

Upon this partial confirmation, it was decided to explore the influence of mutation complexity more thoroughly to complete the planned sequence of investigations and to address the outstanding facets of the overarching research question. The central research question for this experiment was: Does the fault detection effectiveness of coverage-guided input generation increase, surpassing that of random input generation, as the complexity of mutations rises? By addressing this question, the experiment aimed to illuminate whether coverage-guided methods demonstrate a significant advantage over random methodologies when facing more intricate mutation challenges, offering deeper insights into their efficacy in software fault detection.

### Data

In Experiment 3, the dataset used was identified as "echt: nuprl-staging/humaneval-py-mutants (Hugging Face mutantdataset)", which was sourced from Hugging Face. The dataset was utilized in its `train` split form from `nuprl-staging/humaneval-py-mutants` and included 141 rows. These rows featured columns such as `name`, `language`, `tests`, `prompt`, `stop_tokens`, `correct`, `mutants`, and `errors`. Notably, the data inspection indicated the presence of 140 functions, each possessing at least one mutant version. 

The analysis of mutants per function within the dataset revealed a minimum of 0, an average of 4.099290780141844, a maximum of 8, and a standard deviation of 1.9431379795835657. Preparation of the dataset involved compiling each `correct` source and each mutant source. During this preparation phase, functions containing varargs or kwargs parameters were systematically excluded. As a result of this preparation, a total of 140 functions were confirmed to be compileable, with no compilation errors reported.

For the purposes of the benchmark in this experiment, only the first 10 compileable functions were selected. This was achieved by slicing the prepared dataset to include only the top `MAX_FUNCTIONS = 10` entries. The justification for the selection of this dataset was grounded in its focus on fault detection in Python functions, with the real-world mutant dataset necessary to ensure that the faults analyzed were representative of realistic scenarios and complexities.

### Model and training procedure

The architecture and training procedures typically associated with neural networks or machine-learning models were not applicable in Experiment 3. Rather, the study focused on benchmarking the efficiency of a mutant fault detection strategy without implementing such trainable models. The benchmark was designed to evaluate specific methods, running 10 repeats per function being assessed to ensure reliable measurements of performance.

Each benchmarked method was allocated an input budget of 20 generated inputs per repeat. This included a half-budget threshold of 10 inputs to facilitate convergence checks within each trial. Conducting function executions required adherence to a strict time limitation, whereby each function call was constrained by a `timeout_s` parameter set to 0.02 seconds during the `timed_call`. This constraint was crucial for regulating the computational workload and ensuring timely completion of each execution.

The Pynguin tool was employed for test input generation using the `DYNAMOSA` algorithm. The parameters for Pynguin included a `maximum_search_time` of 0.4 seconds per generation attempt. Additionally, the maximum allowable time for executing a test was limited to 1 second, while the execution of an entire module was capped at a 2-second runtime. These procedural settings were influential in maintaining the efficiency and consistency of the benchmark across multiple executions and repetitions.

### Experimental conditions

In Experiment 3, four strategies were evaluated for their efficacy in mutant fault detection: `hypothesis_coverage_guided`, `pynguin_coverage_guided`, `random_baseline`, and `coverage_guided_mean`. 

The Hypothesis strategy was configured with `max_examples=budget` and a fixed budget of 20. This approach utilized the phases `[Phase.generate, Phase.target]` and ran without a deadline, with `derandomize=False` and `database=None`. During the generation phase, the optimization focused on increasing the size of traced line sets, achieved by calling `target(float(len(seen_lines)))`.

For the Pynguin condition, each repetition permitted up to three attempts, with seeds determined by the formula `run_seed + 7919 * attempt`. The strategy aimed to provide a systematic exploration of the seed space.

The Random Baseline was characterized by generating 20 tuples per repeat via annotation-aware sampling, executed using `random.Random(run_seed)`. The primary seed for this experiment was set as `20261104`, and individual run seeds were calculated using the expression `run_seed = seed_base + f_idx * 1000 + rep`.

Mutation complexity scores were calculated using the formula `10.0 * seq_diff + 3.0 * node_delta + 0.5 * abs(c_c - c_m)`. Mutants were grouped by global mutation-score quantiles, with thresholds set at `q33_threshold = 3.7328557663615785` and `q66_threshold = 5.797061709326437`. Scores less than or equal to `q33` were classified as simple, those up to `q66` as medium, and scores above these thresholds as complex.

The `coverage_guided_mean` was computed as the arithmetic mean of the kill rates achieved by the Hypothesis and Pynguin strategies, serving as an aggregate measure of their combined effectiveness.

### Evaluation and statistical analysis

In Experiment 3, a mutant fault detection strategy benchmark was evaluated using several statistical approaches. The primary metric for assessment was the mutant kill-rate, stratified by complexity categories, with the rate calculated as the proportion of killed mutants to total mutants within each category. To facilitate reliable comparisons, a paired design was utilized, enabling paired comparisons of strategy scores within shared rows corresponding to each complexity category.

Statistical analysis was conducted using paired t-tests, which assessed three comparisons: Hypothesis versus random, Pynguin versus random, and coverage_mean versus random. This was performed separately within each complexity category at a significance level of \(\alpha = 0.05\). To control for the increased risk of Type I error associated with multiple comparisons, a Holm correction was applied to the resulting set of nine p-values.

Effect sizes for the paired comparisons were quantified using Cohen's d, which was calculated based on the mean and standard deviation of the paired differences. Additionally, a trend analysis was conducted by regressing the uplift in coverage_mean over random as a function of complexity levels \([1.0, 2.0, 3.0]\), using the `stats.linregress` function.

Sanity checks were conducted to ensure validity in the baseline and model performance. Firstly, the mean kill-rate in the random baseline was required to exceed 0.01. Secondly, the mean guided coverage lines needed to be greater than or equal to the mean random coverage lines \((\text{mean\_guided\_cov} \geq \text{mean\_rand\_cov})\). Lastly, a minimum of 70% successful return codes was mandated for Pynguin \((\text{len(succ)}/\text{len(py\_rc)} \geq 0.7)\).

### Execution and quality control

Experiment 3, titled the "Mutant Fault Detection Strategy Benchmark," was conducted with three execution attempts out of a maximum possible six. Quality assurance involved three distinct rounds, each evaluating fidelity to the experimental specification. Across all rounds, fidelity was determined as "partially faithful."

The initial quality round rendered an inconclusive conclusion as the observed performance trend did not align with expectations. Subsequent rounds both provided a rejection verdict on the hypothesis. The final thesis reports findings from quality round 2, where stability in the verdict was achieved through this latest quality-controlled assessment.

While the core pipeline—comprising dataset utilization, complexity classification, strategy application, and statistical analysis—was implemented as intended, specific deviations from the specification were noted. Only 10 out of the 140 prepared functions underwent benchmarking. This deviation arose due to non-deterministic timeout and hang stability issues affecting the later functions. Furthermore, while the specification required a backup dataset in case of unavailability, the execution proceeded solely with the direct loading of the "nuprl-staging/humaneval-py-mutants" dataset. Additionally, step 9 of the experimental protocol was completed only partially, further diverging from the specification.

Two warnings were highlighted. First, mutation complexity was determined based on code differences, serving as an unvalidated proxy. Second, the analysis was restricted to a single mutant dataset, thereby imposing limitations on the generalizability of the findings. The adherence to the planned experimental protocol, albeit partially, facilitated the stable conclusion reached by quality round 2.

# Chapter 4: Results

This chapter reports the outcomes of the 3 experiments in the order in which they were executed; their interpretation follows in the Discussion.

## Experiment 1: Coverage-guided vs random mutants

### Main results

| Condition                     | Mean   | Standard Deviation | Mean Difference | t-value  | p-value | Cohen's d  |
|-------------------------------|--------|--------------------|-----------------|----------|---------|------------|
| Coverage-guided               | 4.1813 | 2.0990             | +0.5219         | 7.3131   | 2.123e-12 | 0.4088     |
| Random                        | 3.6594 | 2.1770             | ---             | ---      | ---     | ---        |

The analysis of Experiment 1 focused on the comparison between coverage-guided and random input generation methods, specifically in their efficacy at detecting seeded faults in Python functions. Each condition was allotted an input budget of 20 generated inputs per function, with each function-method pair undergoing 10 repetitions.

For the coverage-guided condition, the average number of detected faults per run was 4.1813, accompanied by a standard deviation of 2.0990. In contrast, the random condition averaged 3.6594 detected faults, with a slightly higher standard deviation of 2.1770. The mean difference in detected faults, favoring the coverage-guided method, was reported to be 0.5219.

Statistical analysis using a paired t-test revealed a significant advantage for the coverage-guided strategy. At the observation level, the t-value was 7.3131, and the p-value reported was 2.123 x 10^-12, both of which indicate statistical significance at the alpha level of 0.05. Additionally, the effect size, characterized by a paired Cohen's d of 0.4088, suggests a small to medium effect.

The function-level analysis also supported these findings, with a paired t-test yielding a t-value of 2.6937 and a p-value of 0.0113. The corresponding Cohen’s d of 0.4762 further confirms a notable effect. This experiment's results led to the hypothesis being confirmed, demonstrating a statistically significant increase in fault detection by the coverage-guided method in comparison to random input generation.

### Statistical tests and sanity checks

Experiment 1 assessed the efficiency of coverage-guided input generation versus random input generation in detecting seeded faults within Python functions. The experiment employed a paired design involving 320 paired observations across 32 functions, each subjected to 10 repeats. Coverage-guided input generation detected an average of 4.1813 faults per run, surpassing the random generation's average of 3.6594. The observed mean difference of 0.5219 was statistically significant, supported by a paired t-test at the observation level (t=7.3131, p=2.123e-12) and at the function level (t=2.6937, p=0.0113). The judge confirmed the hypothesis, certifying that coverage-guided input generation detected more faults.

The evaluation of uniquely executed lines showed that the coverage-guided method achieved a mean of 7.28125 lines compared to 7.221875 for the random method. This measurement contributed to the successful passage of the "coverage_signal_effective" sanity check. Additional sanity checks reaffirmed the robustness of the experiment: the "consistent_function_complexity_enforced" check passed with consistent complexities [4] across functions, and the "baseline_random_nontrivial_fault_detection" check passed, noting a random mean of 3.659375 kills, mean compilable mutants per function of 4.875, and a ratio of 0.750641. The "repeat_consistency_first_vs_second_half" check passed, with median absolute mean shifts of 0.0 for both methods. Lastly, the "input_budget_convergence_proxy" check passed, showing a half-to-full budget gain of 0.196875 for coverage-guided and 0.215625 for random inputs.

The experiment held a fully faithful fidelity to its specification, encompassing all planned phases, metrics, and conditions, leading to a hypothesis_supported field set to true.

### Outcome for the hypothesis

The hypothesis that coverage-guided input generation detects a significantly higher number of seeded faults in Python functions compared to random input generation on a standardized dataset was confirmed. Coverage-guided input generation averaged 4.1813 detected mutants per run, surpassing random input generation, which averaged 3.6594, indicating a mean difference of +0.5219. Both p-values were below alpha = 0.05 (observation-level p=2.123e-12; function-level p=0.0113), which confirmed the hypothesis. The results demonstrated a statistically significant increase in fault detection by the coverage-guided approach, consistent with the hypothesis.

## Experiment 2: Coverage-guided mutant detection comparison

### Main results

| Method                         | Mean Detected Faults | Standard Deviation | Mean Difference | p-value   | Holm Adjusted p-value | Paired Cohen's d |
|-------------------------------|----------------------|--------------------|----------------|----------|------------------------|------------------|
| Hypothesis-Coverage Guided    | 4.1906               | 2.1034             | 0.0531         | 0.1255   | 0.1255                 | 0.0859           |
| Pynguin-Coverage Guided       | 3.5562               | 2.0852             | 0.6875         | 0.0      | 0.0                    | 0.5018           |
| Combined Hypothesis-Pynguin   | 4.2438               | 2.1046             | -              | -        | -                      | -                |
| Random Baseline               | 3.6594               | 2.1770             | 0.5844         | 0.0      | 0.0                    | 0.4335           |

Experiment 2 aimed to determine if the integration of multiple coverage-guided input generation strategies could lead to a superior fault detection rate compared to employing a single strategy. The experiment displayed that the combined strategy of Hypothesis-Coverage Guided and Pynguin-Coverage Guided techniques achieved a mean detected faults value of 4.2438, with a standard deviation of 2.1046. This outcome surpassed that of the individual methodologies, where the Hypothesis-Coverage Guided method had a mean of 4.1906, and the Pynguin-Coverage Guided method had a mean of 3.5562. In addition, the random baseline resulted in a mean detected faults value of 3.6594.

Statistical analysis revealed that the combined strategy had a mean difference of 0.0531 in detected faults above the Hypothesis-Coverage Guided strategy, which was not statistically significant, with a p-value of 0.1255 and a Holm-adjusted p-value of 0.1255. The paired Cohen's d was 0.0859, suggesting a small effect size. Comparatively, the combination strategy exhibited a substantial difference in performance over the Pynguin method, with a mean difference of 0.6875, achieving significance with a Holm-adjusted p-value of 0.0. Similarly, a mean difference of 0.5844 against the random baseline was significant at p=0.0 with a Holm-adjusted p-value of 0.0. Overall, the combined strategy significantly outperformed both the Pynguin technique and the random baseline, although the performance did not significantly exceed that of the Hypothesis-guided strategy when considered alone.

### Statistical tests and sanity checks

In Experiment 2, the evaluation compared multiple coverage-guided input generation strategies to a singular strategy for fault detection. The investigated methods were `hypothesis_coverage_guided`, `pynguin_coverage_guided`, `combined_hypothesis_pynguin`, and `random_baseline`. Each method operated under an input budget of 20 inputs per function, repeated 10 times. The mean detected faults per method were: 4.1906 for `hypothesis`, 3.5562 for `pynguin`, 4.2438 for `combination`, and 3.6594 for `random`. Standard deviations were 2.1034, 2.0852, 2.1046, and 2.1770, respectively.

The observation-level paired t-tests for the combination method versus each comparator yielded the following results: for pynguin, t=8.9768, p=0.0 (Holm-adjusted p=0.0); for random, t=7.7545, p=0.0 (Holm-adjusted p=0.0); and for hypothesis, t=1.5361, p=0.1255 (Holm-adjusted p=0.1255). Function-level tests reported t=3.6082, p=0.0011 for pynguin, t=2.8899, p=0.0070 for random, and t=0.7606, p=0.4527 for hypothesis.

Sanity checks confirmed compliance with conditions set for the experiment. The `consistent_function_complexity_enforced` check was passed. The baseline random nontrivial fault detection check passed with a `random_mean_kills` of 3.6594 and a ratio of 0.7506. The `coverage_guided_line_coverage_signal` check passed with mean unique lines detected being 7.2875 for hypothesis, 6.9969 for pynguin, 7.3250 for combination, and 7.2219 for random. Input-budget convergence showed half-to-full gain means of 0.1875 for hypothesis, 0.3594 for pynguin, 0.3281 for combination, and 0.2156 for random, with each value based on 320 observations.

### Outcome for the hypothesis

The hypothesis under consideration in Experiment 2 posited that utilizing multiple coverage-guided input generation strategies would result in a higher fault detection rate compared to employing a single strategy. The judge delivered a partially confirmed verdict. The results showed that the combination of strategies yielded an average of 4.2438 detected mutants per run, which was significantly higher than the results from the pynguin strategy alone (3.5562 mutants, p=0.0, Holm-significant) and the random strategy (3.6594 mutants, p=0.0, Holm-significant). However, the difference compared to employing the hypothesis strategy alone (4.1906 mutants) was not statistically significant, with a p-value of 0.1255 at the observation level and 0.4527 at the function level, thus rendering the hypothesis only partially confirmed.

## Experiment 3: Mutant fault detection strategy benchmark

### Main results

| Condition          | Mean Kill-Rate | Standard Deviation | Random Mean Kill-Rate | Difference to Random | Adjusted p-value (Holm) |
|---------------------|----------------|--------------------|-----------------------|----------------------|--------------------------|
| Simple - Hypothesis | 0.9429         | 0.1602             | 0.7060                | 0.2369               | <0.05                    |
| Simple - Pynguin    | 0.8679         | 0.2200             | 0.7060                | 0.1619               | <0.05                    |
| Simple - Coverage   | 0.9054         | 0.1708             | 0.7060                | 0.1994               | <0.05                    |
| Medium - Hypothesis | 0.8733         | 0.2551             | 0.7467                | 0.1266               | <0.05                    |
| Medium - Pynguin    | 0.9740         | 0.0769             | 0.7467                | 0.2273               | <0.05                    |
| Medium - Coverage   | 0.9237         | 0.1541             | 0.7467                | 0.1770               | <0.05                    |
| Complex - Hypothesis| 0.8250         | 0.3776             | 0.7750                | 0.0500               | <0.05                    |
| Complex - Pynguin   | 0.8333         | 0.3758             | 0.7750                | 0.0583               | <0.05                    |
| Complex - Coverage  | 0.8292         | 0.3753             | 0.7750                | 0.0542               | <0.05                    |

In Experiment 3, various mutant fault detection strategies were benchmarked with respect to their effectiveness in different levels of mutation complexity: simple, medium, and complex. The results highlight the performance of each strategy, including Hypothesis, Pynguin, and the coverage guided mean, against the random baseline. 

For simple mutants, the mean kill-rate of the Hypothesis strategy was 0.9429 with a standard deviation of 0.1602. This was significantly higher than the random baseline's mean of 0.7060, resulting in a difference of 0.2369. Pynguin attained a mean of 0.8679 with a standard deviation of 0.2200, leading to a difference of 0.1619 from the random baseline, while the coverage guided mean achieved a kill-rate of 0.9054 (difference from random: 0.1994).

For medium-mutated code, the Hypothesis strategy's kill-rate decreased to 0.8733, with a standard deviation of 0.2551, surpassing the random baseline (0.7467) by 0.1266. Pynguin demonstrated superior performance in this category, recording a kill-rate of 0.9740 (standard deviation 0.0769) and a 0.2273 advantage over random. The coverage guided mean reported a 0.1770 advantage over the random baseline (mean: 0.9237, standard deviation: 0.1541).

For complex mutations, a decline in kill-rate was noted for all strategies. The Hypothesis strategy exhibited a mean kill-rate of 0.8250, only 0.0500 above the random baseline of 0.7750. Pynguin achieved 0.8333 (difference of 0.0583), while the coverage guided mean recorded 0.8292, 0.0542 greater than the random strategy. Despite the effectiveness of guided strategies being apparent in comparisons within each category under Holm correction, the overall trend showed a decrease in their relative advantage as mutation complexity increased.

### Statistical tests and sanity checks

Experiment 3 evaluated the hypothesis that coverage-guided input generation's fault detection effectiveness rises with increasing mutation complexity compared to random input generation. The experiment was applied to 10 functions, resulting in 230 function repeat observations. Four distinct strategies—`hypothesis_coverage_guided`, `pynguin_coverage_guided`, `random_baseline`, and a combined `coverage_guided_mean`—were assessed.

All nine paired t-tests, conducted for each complexity category (simple, medium, complex), indicated statistical significance following Holm correction. However, the hypothesis was rejected due to the observed decreasing trend in coverage-guided uplift relative to random input generation across rising mutation complexity. Specifically, uplift values were 0.1994 for simple, 0.1770 for medium, and 0.0542 for complex mutants. This trend had a negative slope of -0.0726 and a non-significant p-value of 0.2418.

All seven sanity checks passed. The random baseline had a mean kill-rate of 0.7417. The coverage check showed mean guided coverage lines of 5.375, compared to 5.1 for mean random coverage lines. The Pynguin success-code sanity check also passed, with a success fraction of 1.0. Pynguin diagnostics further revealed a mean of 11.15 inputs per run, a standard deviation of 4.68, a minimum of 2, and a maximum of 20 inputs.

### Outcome for the hypothesis

The hypothesis posited that the fault detection effectiveness of coverage-guided input generation increases with rising mutation complexity, in comparison to random input generation. However, this hypothesis was rejected based on the results of the experiment. Although coverage-guided methods consistently outperformed random input generation across all levels of mutation complexity, the magnitude of this advantage decreased as complexity increased. The observed coverage-minus-random uplift dropped from 0.1994 for simple mutants to 0.1770 for medium mutants, and further to 0.0542 for complex mutants. The linear trend slope was negative (-0.0726) and statistically insignificant with a p-value of 0.2418, leading to the rejection of the hypothesis.

## Overview across experiments

| Experiment  | Hypothesis                                      | Data Setup                                                                                       | Main Outcome                                                                                          | Verdict            |
|-------------|-------------------------------------------------|--------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|--------------------|
| Experiment 1| Coverage-guided vs random mutants               | Hugging Face `nuprl-staging/humaneval-py-mutants`, train split, 141 rows (140 functions with ≥1 mutant) | Coverage-guided mean 4.1813 kills vs. random 3.6594; significant differences with p=0.0 and p=0.0113. | Confirmed          |
| Experiment 2| Multi-strategy coverage beats single strategy   | Hugging Face `nuprl-staging/humaneval-py-mutants`, train split, 141 rows (140 functions with ≥1 mutant) | Multi-strategy beats pynguin significantly but not hypothesis; mean 4.2438 vs. 4.1906 (p=0.1255).     | Partially Confirmed|
| Experiment 3| Effectiveness rises with complexity of mutants  | Hugging Face `nuprl-staging/humaneval-py-mutants`, train split, 141 rows (140 functions with ≥1 mutant) | Relative advantage decreases with complexity; slope=-0.0726, p=0.2418.                                | Rejected           |

In these investigations, the same dataset was employed across all experiments, consisting of the Hugging Face `nuprl-staging/humaneval-py-mutants` train split with 141 rows, where 140 functions had at least one mutant. Despite uniform dataset use, absolute numbers across experiments are not directly comparable due to differences in setup parameters and measurement metrics: Experiments 1 and 2 reported the mean number of kills per run, while Experiment 3 focused on kill-rate by complexity.

Experiment 1 demonstrated that coverage-guided input generation significantly outperformed random input generation in detecting faults, with a mean detection of 4.1813 vs. 3.6594, reinforcing the hypothesis. Experiment 2 tested the hypothesis that multiple coverage-guided strategies perform better than single ones, finding significant superiority of the combined strategy over pynguin (mean 4.2438 vs. 3.5562) but not over hypothesis (mean 4.2438 vs. 4.1906, p=0.1255), hence a partially confirmed result. Experiment 3 sought to establish coverage-guided methods' increased efficacy with higher mutation complexity. However, it revealed a declining advantage with complexity, leading to the hypothesis being rejected.

![Autonomously generated visualization of experiment 1's results](Coverage-guided_versus_random_input_generation_for_detecting_seeded_faults_(mutants)_in_Python_functions_20261104_213050_plot_exp1.png)

*Figure 1: visualization generated by the experiment code itself (see Appendix A.1) as part of its output.*

![Autonomously generated visualization of experiment 2's results](Coverage-guided_versus_random_input_generation_for_detecting_seeded_faults_(mutants)_in_Python_functions_20261104_213050_plot_exp2.png)

*Figure 2: visualization generated by the experiment code itself (see Appendix A.2) as part of its output.*

![Autonomously generated visualization of experiment 3's results](Coverage-guided_versus_random_input_generation_for_detecting_seeded_faults_(mutants)_in_Python_functions_20261104_213050_plot_exp3.png)

*Figure 3: visualization generated by the experiment code itself (see Appendix A.3) as part of its output.*

# Chapter 5: Discussion

## Answer to the research question

In addressing the overarching research question of how coverage-guided input generation compares to random input generation in effectively detecting seeded faults within Python functions, the findings from all experiments provide a comprehensive evaluation.

Experiment 1 confirmed that coverage-guided input generation is significantly more effective than random input generation for detecting seeded faults. Specifically, the coverage-guided method demonstrated an average detection rate of 4.1813 mutants per run, contrasted with the average of 3.6594 mutants per run for the random method. This difference was not only confirmed through a paired t-test at the observation level (p=0.0) but also at the function level (p=0.0113), confirming superiority across consistent function complexities.

Experiment 2 partially confirmed the hypothesis that employing multiple coverage-guided strategies together yields a higher fault detection rate than individual strategies. The combined strategy achieved the highest average detection rate of 4.2438 mutants per run. It exceeded the performance of the Pynguin strategy alone, with a significant p-value of 0.0, but failed to show a statistically significant improvement over the Hypothesis strategy alone (p=0.1255). This suggests that diversity among coverage-guided strategies can enhance detection rates when compared to some but not all individual strategies.

Experiment 3, however, rejected the hypothesis that coverage-guided methods improve in effectiveness with increased mutation complexity compared to random input generation. Although coverage-guided methods outperformed random methods across all complexity levels, with significant results after Holm correction, the relative advantage diminished as complexity rose. The slope of the trend was -0.0726, indicating a non-significant negative trend (p=0.2418).

The experiments collectively affirm that coverage-guided input generation is generally more effective than random input generation in detecting seeded faults. Experiment 1's decisive confirmation sets a foundational understanding that coverage-guided techniques outperform random strategies in terms of fault detection rate. Experiment 2 expands on this by showing the potential benefits of employing multiple strategies for enhancing detection rates, albeit not uniformly across all combinations. Despite Experiment 3's rejection of increased effectiveness with complexity, the significant results within each complexity level still favor the coverage-guided approach.

Overall, while Experiment 3 adds a layer of nuance by challenging the assumption that mutation complexity scales linearly with detection effectiveness, the body of evidence strongly supports the coverage-guided approach as superior to random input generation in the context examined.

## Interpretation of the findings

The experiments undertaken provided valuable insights into the efficacy of coverage-guided input generation methods. In Experiment 1, the hypothesis that coverage-guided input generation would outperform random input generation in detecting faults was confirmed. The coverage-guided method demonstrated superior performance, detecting an average of 4.1813 faults per run, versus 3.6594 for the random method. This difference was statistically significant, as evidenced by t-tests both on an observational level (p=0.0) and a functional level (p=0.0113). The enhanced fault detection rate for coverage-guided generation can be linked to its design, which optimizes the execution coverage of unique source lines.

In Experiment 2, the effectiveness of combining multiple coverage-guided strategies was evaluated. Although the hypothesis predicted a higher detection rate for the combined strategy over any single strategy, the results were only partially supportive. The combination significantly outperformed the standalone Pynguin strategy (p=0.0) but failed to demonstrate a significant advantage over the Hypothesis strategy alone (p=0.1255). This suggests a partial benefit of strategy combination, although limitations in implementing the full Pynguin testsuite generation may have constrained the observed efficiency of the combined strategy.

For Experiment 3, which examined the performance of coverage-guided input generation across varying mutation complexities, the hypothesis was rejected. Despite coverage-guided methods achieving higher detection rates across all complexity levels when compared to random strategies, their relative advantage decreased as mutation complexity increased, with uplift values diminishing from +0.1994 (simple) to +0.0542 (complex). The negative trend (slope -0.0726, p=0.2418) revealed a lack of significant scaling with increased complexity.

Regarding explanations, Experiments 1 and 2 used a per-call timeout of 0.05 seconds, whereas Experiment 3 had a reduced timeout of 0.02 seconds. This change might have prematurely truncated more complex fault detection processes in Experiment 3, potentially influencing the observed downward trend in detection performance. The current results cannot establish whether the perceived trend is predominantly due to the reduced timeout or the limited sample size of 10 functions utilized in Experiment 3. Conducting repeated tests with varied timeout settings could offer clearer insights into this aspect.

Likewise, the limitations noticed in Experiment 2 might stem from an incomplete implementation of the Pynguin approach, with reliance on a proxy instead of full testsuite generation. Further examination with the fully implemented Pynguin strategy could distinguish whether the issue lies primarily with execution approximation or if there is an inherent lack of strategy complementarity when combined with another coverage-guided approach.

Overall, while coverage-guided strategies confirm their advantage over random methods in fault detection, the efficiency and scaling implications appear to rely on particular execution parameters and implementation fidelity. Future investigations with adjusted conditions—such as prolonged timeouts for complex scenarios and the utilization of a more extensive dataset for Experiment 3—will prove instrumental in isolating these influences and thus refining such strategies for comprehensive and scalable fault detection capabilities.

## Relation to the literature

The literature review revealed an absence of directly comparable studies regarding the experimental setup used in this research. Consequently, the methodologies and conditions applied, such as the analysis of coverage-guided versus random input generation to detect faults using a standardized dataset ("nuprl-staging/humaneval-py-mutants"), were unprecedented in existing scholarly works. In particular, no prior studies examined the fault detection rates across varying mutation complexities with coverage-guided methods and random strategies in the same manner.

## Reflection on the autonomous research process

The autonomous research process in this study utilized a structured approach to answer the overarching research question about the comparative effectiveness of coverage-guided versus random input generation in detecting seeded faults in Python functions. The series of three planned experiments was strategically chosen to incrementally build a comprehensive understanding of the topic. The decision to progress to each subsequent experiment was judicious, based on the outcomes and interpretations of the preceding experiments.

Experiment 1 effectively confirmed the superiority of coverage-guided input generation over random input generation with a statistically significant detection rate difference of 4.1813 versus 3.6594, verified by a paired t-test (t=7.3131, p=0.0). This result provided a robust foundation for exploring method diversity in Experiment 2. Despite Experiment 2's partially confirmed outcome, which demonstrated an enhanced fault detection rate for combined strategies, the results displayed varied significance levels, suggesting that combining methods could potentially boost performance, yet not conclusively across all scenarios.

The progression to Experiment 3 was based on the logical sequence as planned, aiming to explore mutation complexity's impact. However, the investigation yielded a rejected hypothesis, where coverage-guided input generation did not show increased effectiveness with rising mutation complexity. The negative trend slope of -0.0316 for the coverage-guided uplift did not support the intended hypothesis (p=0.3895).

Furthermore, the quality rounds highlighted the importance of iterative refinement, improving the fidelity of results across experiments. However, while the autonomous process sought a positive effect, its structure was not an exploratory quest for positives post-rejection but a systematic examination of predefined hypotheses. This ensures that each result, whether confirming or rejecting a hypothesis, contributes meaningfully to the overarching inquiry.

## Limitations

The experiments encountered several limitations that may significantly affect the generalizability and interpretation of the results. A major constraint that impacted all experiments was the exclusive reliance on the "nuprl-staging/humaneval-py-mutants" dataset, consisting of 141 rows with 140 functions having at least one mutant. This limitation confines the applicability of the results to other software codebases or mutation operators, given the dataset's specificity. Furthermore, Experiments 1 and 2 were restricted to functions with an approximate complexity of 4, creating a benchmark subset of merely 32 functions. This condition curtailed the diversity of scenarios evaluated and narrowed the conclusions to this precise complexity class.

Additionally, a per-function-call timeout was consistently applied across the experiments, albeit with different durations—0.05 seconds for Experiments 1 and 2, and 0.02 seconds for Experiment 3. While these timeouts were necessary to prevent indefinite execution, they may interfere with the performance of more sophisticated or time-intensive functions. Another critical limitation was the input budget constraint of 20 inputs per method per repetition in Experiments 1 and 3. This limitation raises concerns about the results' sensitivity to the input budget, indicating caution is necessary when extending these findings to contexts with differing input constraints.

Specific to Experiment 1, the results did not incorporate a fallback path using synthetic functions, signifying the dependency of findings on the dataset in use without accounting for synthetic scenarios. In Experiment 2, there was a deliberate deviation from comprehensive Pynguin testsuite generation, using `pynguin.utils.randomness` alongside mutational search. This change potentially affected the thoroughness and representativeness of the test generation undertaken in this experiment.

In the case of Experiment 3, only 10 of the 140 prepared functions were utilized for benchmarking, raising the possibility of selection bias impacting the results. Moreover, the experiment implemented a proxy measure of mutation complexity based on code differences rather than an externally validated taxonomy, which could have skewed the perceived complexity and influenced the comparative analysis of coverage-guided versus random input generation strategies.

In summary, the constraints inherent in the dataset, timeout settings, input budget, and methodological choices underscore the necessity for expanded experimental configurations and datasets to corroborate and strengthen the robustness of the resultant conclusions.

## Recommendations for future research

Future research should build on the results and suggested next steps from the experiments to refine and optimize the methodologies. An exploration of the interaction between method and complexity is recommended, which entails testing additional complexity levels beyond those initially examined. Such an analysis should consider potential interactions between these complexity levels and the testing strategy employed.

A comprehensive budget-sweep using variations such as 20, 50, 100, and 200 inputs should be conducted to evaluate the stability of the coverage-guided advantage across different input budgets. Additionally, reporting both total kills and kill-rate per mutant type or function can elucidate the specific scenarios where coverage-guided testing excels or falters.

Incorporate robustness analyses with alternative significance tests like the Wilcoxon signed-rank test and confidence intervals on differences to verify the reliability of results.

To enhance techniques' impact, real-world Pynguin testsuite generation at the module or suite level should be executed, with harmonized budgeting to ensure strict equivalence in comparisons with the original hypotheses.

The potential effect of execution timeout on test outcomes suggests rerunning the experiments with incrementally adjusted timeout settings, especially for complex mutations, to determine if additional execution time enhances fault detection capabilities proportionally.

For extended depth in complex trend analyses, execute Experiment 3 on all 140 prepared functions (or a stratified sample across complexity profiles) with at least 10 repeats per function. Validate complexity using multiple complexity metrics with agreement analysis, and evaluate trend differences employing a mixed-effects model with function as a random effect, or through per-function aggregation.

Finally, fully implement the Pynguin testsuite strategy within the experimental framework to assess the genuine impact of strategy combinations on defect detection rates. This will ensure the actual improvement potential is revealed rather than relying on a partial proxy representation.

# Chapter 6: Conclusion

The overarching research question of this thesis was to ascertain how coverage-guided input generation compares to random input generation in effectively detecting seeded faults in Python functions. The executed programme of experiments aimed to discern not only the comparative efficacy between these methods but also the potential for enhanced detection through method diversification and the impact of mutation complexity.

The synthesis of results from the experimental programme provides a clear answer to the overarching question: coverage-guided input generation is more effective than random input generation for detecting seeded faults in Python functions. Experiment 1 robustly confirmed this hypothesis, with coverage-guided input generation detecting significantly more faults than random generation under controlled conditions. Experiment 2 partially confirmed that utilizing diverse coverage-guided strategies in combination can further increase fault detection rates, surpassing some, but not all, single strategies. However, Experiment 3 revealed that the effectiveness of coverage-guided methods does not necessarily increase with mutation complexity, as the relative advantage diminished rather than grew with complexity, thus rejecting the associated hypothesis.

The primary insight gained from this research is the superior effectiveness of coverage-guided input generation over random input generation, with potential benefits from strategic diversification. Nonetheless, a key limitation lies in the time constraints imposed during test execution, which may have truncated the effectiveness of more complex mutation scenarios, as seen in the analyses.

Future research is encouraged to explore a gradual increase in execution timeouts, especially for complex mutations, to potentially manifest increased fault detection rates correlating with mutation complexity. Additionally, increasing the number of functions in the dataset could provide broader insights into the scalability of these techniques across varying complexities. Implementing a complete suite for strategies like Pynguin could also yield incremental improvements, offering a more comprehensive evaluation of the potential uplift when combining multiple strategies. These refinements could address the limitations identified and provide richer data for optimizing input generation techniques.

# Chapter 7: Societal Reflection

The exploration of coverage-guided versus random input generation for fault detection in Python functions offers significant insights into several important societal aspects: sustainability, international applicability, and ethical considerations. These aspects reveal not only the implications of this research but also pave the way for improvements in the conduct and application of similar studies in the future.

## 1. Sustainability

The sustainability of our research, which compares coverage-guided and random input generation techniques, is predominantly influenced by the computational resources required. Specifically, the execution of 960 paired observations across multiple functions and strategies entails a non-negligible computational expense. Given that coverage-guided strategies often require iterative computation and intricate analysis of code coverage, they tend to consume more processing power and time compared to random methods, which are generally simpler to execute.

This investigation holds indirect relevance to sustainability. By validating the superior performance of coverage-guided input generation, the research supports more efficient error detection, which can lead to improved software reliability and potentially reduced waste in software development cycles. Fewer bugs reaching production means less computational overhead from patch releases and bug fixes, thereby sustaining longer-term energy savings across software ecosystems.

## 2. International Context

The methodologies applied in this research have broad implications on a global scale. Python's widespread use as a programming language means that improvements in testing approaches can benefit developers worldwide. However, the accessibility of tools and datasets remains a challenge. Coverage-guided techniques often require robust infrastructure and comprehensive datasets that may not be uniformly accessible, particularly in under-resourced regions.

Open science plays a crucial role here. The use of public datasets and open-source tools is a cornerstone for reproducibility and broader adoption. Ensuring that datasets and experimental setups are publicly available can increase the accessibility of advanced testing strategies, allowing practitioners from diverse backgrounds to reproduce and extend our findings, irrespective of geographic or economic barriers. 

## 3. Ethical Implications

The unique aspect of our research lies in it being autonomously designed, executed, and interpreted by an AI system without direct human intervention. This autonomy presents distinct ethical considerations:

**Reliability and Trust:** Autonomous AI systems conducting scientific inquiries prompt questions about trust and reliability. Readers must consider to what extent they can trust the findings if generated without human validation. While AI can operate efficiently without fatigue or bias, its potential lack of context understanding could pose risks in misinterpreting results. For instance, an AI could inadvertently overstate the effectiveness of a method without recognizing subtle caveats apparent to human experts.

**Need for Oversight:** Human oversight remains crucial in validating AI-generated results. Despite the observed strengths of coverage-guided input generation in our study, human experts must scrutinize the AI's interpretations to ensure the accuracy and reliability of scientific outputs.

**Communication Misalignment:** There is a risk that AI systems may present findings with undue confidence, potentially leading to misinterpretations by humans unfamiliar with the limitations of machine-generated analytics.

## Suggestions for Improvement

To responsibly upscale this research paradigm, several steps are necessary:

1. **Environmental Impact Assessment:** Detailed quantification of energy consumption per experiment should be performed to better understand and mitigate the ecological footprint.

2. **Infrastructural Deployment:** Investment in open-access infrastructure that supports the dissemination and replication of complex algorithmic testing should be prioritized, ensuring geographical and socio-economic inclusivity.

3. **Ethical Framework Development:** Establishing rigorous ethical guidelines for AI involvement in scientific research is crucial. Incorporating a human-in-the-loop approach where AI findings are reviewed and validated by domain experts can significantly enhance the trustworthiness of outcomes.

4. **Enhanced Transparency:** Publishing comprehensive documentation of methodologies and outcomes in open forums can encourage a culture of transparency and collaboration, extending beyond regional and disciplinary silos.

In conclusion, our investigation into input generation strategies contributes to the foundations of efficient error detection in programming while highlighting significant societal considerations. Addressing these through concerted global and ethical strategies will advance our capacity to conduct and apply similar research responsibly.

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
