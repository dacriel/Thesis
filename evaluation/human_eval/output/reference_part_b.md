# Reference answers for part B

Made by `reference_part_b.py` with the rules in `REFERENCE_RULES.md`. The answers were chosen by an LLM (Claude) that already knew the answers of the LLM grader. They have not been checked by a human yet. Pages refer to the reading version (PDF page).

## Run 1: Bloom filters and HyperLogLog

| # | Question | Answer | Also accepted | Evidence |
|---|---|---|---|---|
| B1 | data named for each experiment | **yes** | - | p. 15: "the dataset comprised a synthetic integer stream"<br>p. 18: "a synthetic dataset was employed to evaluate the memory-accuracy performance"<br>p. 20: "a synthetically generated uint64 integer stream" |
| B2 | repetitions stated for each experiment | **yes** | - | p. 16: "eight independent trials were conducted with seed values ranging from 1 to 8"<br>p. 19: "leading to 8 repetitions per condition"<br>p. 21: "data generated from 8 paired seeds" |
| B3 | test or decision rule named for each experiment | **yes** | - | p. 17: "did not exceed 0.35"<br>p. 19: "several one-sample t-tests were conducted for each"<br>p. 22: "with significance determined by a Holm-adjusted p-value threshold of 0.05" |
| B4 | explicit outcome for each experiment | **yes** | - | p. 24: "the judge rendered the hypothesis as partially confirmed"<br>p. 25: "The results of Experiment 2 partially confirmed this hypothesis"<br>p. 26: "The judge's verdict on the hypothesis was 'partially confirmed'" |
| B5 | outcomes match the reported numbers | **yes** | - | p. 24: "failure to meet memory constraints universally"<br>p. 25: "could only be achieved for m=2048"<br>p. 27: "both methods exhibited identical error rates with a p-value of 1.0"<br>In each experiment one half of the hypothesis holds and the other half does not. |
| B6 | main number of the abstract is in the results | **yes** | - | p. 2: "the ~1.5KB memory target was achieved only at m=1024"<br>p. 27: "memory target of ~1.5 KB achieved only for m=1024" |
| B7 | tables match the text | **yes** | - | p. 23: "/ 16384         / 1,202,015,904.0     / 7,033,664.10"<br>p. 23: "with a standard deviation of 7,033,664.10"<br>Every decimal number in the tables and the text of chapter 4 was also compared with the stored run output.  |

Known problems (B8):

- Experiment 3 compares different settings: the combined version gets a target of 0.005 per filter and the standalone version 0.01, so the lower false positive rate follows from the setting. (p. 21)
- The table of experiment 3 gives the Bloom filter alone a cardinality error, which it cannot have. The run output only has this value for the two versions with HyperLogLog. (p. 25)

## Run 2: TSP metaheuristics

| # | Question | Answer | Also accepted | Evidence |
|---|---|---|---|---|
| B1 | data named for each experiment | **yes** | - | p. 12: "sourced from the TSPLIB berlin52 instance"<br>p. 15: "Traveling Salesman Problem (TSP) instance known as 'berlin52'"<br>p. 18: "the dataset utilized was the 'berlin52' instance" |
| B2 | repetitions stated for each experiment | **yes** | - | p. 22: "8-second compute budget across 10 seeds"<br>p. 15: "consistently conducted over 10 shared seeds"<br>p. 19: "Each algorithm underwent 10 repetitions"<br>For experiment 1 the number is only in the results chapter. |
| B3 | test or decision rule named for each experiment | **yes** | - | p. 13: "two-sided paired t-tests to evaluate the performance of the genetic algorithm"<br>p. 16: "paired t-tests to compare the GA_tuned with SA and GA_tuned with ACO"<br>p. 19: "paired t-tests performed on the pairwise comparisons ACO_LS vs ACO" |
| B4 | explicit outcome for each experiment | **yes** | - | p. 21: "This hypothesis was rejected following a fully faithful evaluation"<br>p. 23: "The hypothesis was confirmed. The comparative analysis"<br>p. 25: "The hypothesis was partially confirmed: while ACO" |
| B5 | outcomes match the reported numbers | **partly** | yes | p. 23: "This non-significance in the adjusted p-values supports the hypothesis"<br>Experiment 2 concludes that two methods are comparable because a test is not significant, with ten seeds and an unadjusted p of 0.0618 against ACO. A test that finds no difference does not show that there is none, and the text does not say this. The outcomes of experiments 1 and 3 match their numbers. |
| B6 | main number of the abstract is in the results | **cannot tell** | yes | p. 1: "GA showed inferior performance, with statistically longer tour lengths"<br>The abstract contains no number. A rater who uses the extended abstract finds the same numbers in chapter 4, so 'yes' is also accepted. |
| B7 | tables match the text | **yes** | - | p. 22: "/ ACO              / 7634.6        / 85.55        / +146.7"<br>p. 22: "yielding a mean difference of +146.7"<br>Every decimal number in the tables and the text of chapter 4 was also compared with the stored run output. The table of experiment 1 gives the differences as condition minus GA and the text as GA minus condition, so only the sign differs. |

Known problems (B8):

- All experiments use one instance with 52 cities. (p. 14)
- Experiment 2 takes a test without a significant result as proof that the methods are comparable. (p. 23)

## Run 3: Learned indexes

| # | Question | Answer | Also accepted | Evidence |
|---|---|---|---|---|
| B1 | data named for each experiment | **yes** | - | p. 12: "derived from synthetic key distributions generated using NumPy"<br>p. 15: "identified as "synthetisch: numpy-gegenereerde sleutelverdelingen"<br>p. 18: "synthetic key datasets that were generated using NumPy for three distinct base distributions" |
| B2 | repetitions stated for each experiment | **yes** | - | p. 13: "each condition was subjected to 12 distinct iterations"<br>p. 16: "each condition underwent 12 separate runs"<br>p. 19: "repeated over 12 independent iterations" |
| B3 | test or decision rule named for each experiment | **yes** | - | p. 13: "one-sided paired t-tests with the alternative hypothesis that the performance of the learned index was greater"<br>p. 16: "paired one-sided t-tests, focusing on two hypothesis families"<br>p. 19: "both one-sided and two-sided paired t-tests" |
| B4 | explicit outcome for each experiment | **yes** | - | p. 22: "The judge rejected the hypothesis because the results did not achieve the required 9.8x threshold"<br>p. 23: "This hypothesis was confirmed. The experiment demonstrated that the C++ pybind11"<br>p. 25: "This hypothesis was partially confirmed. While the learned index" |
| B5 | outcomes match the reported numbers | **yes** | - | p. 22: "evidenced by a p-value of 1.0"<br>p. 23: "surpassed the 9.8x threshold, achieving significance with a p-value of 0.0"<br>p. 25: "learned_cv_across_condition_means = 0.2001" |
| B6 | main number of the abstract is in the results | **yes** | - | p. 1: "achieving a mean speedup of 36.3763x with a C++ implementation"<br>p. 23: "averaging 36.3763x overall" |
| B7 | tables match the text | **yes** | - | p. 22: "/ Normal 1M       / 43.4901      / 2.2754"<br>p. 23: "to 43.4901x in the Normal 1M condition"<br>Every decimal number in the tables and the text of chapter 4 was also compared with the stored run output.  |

Known problems (B8):

- Experiments 2 and 3 compare a learned index in C++ with a B-tree in Python, so a part of the speedup comes from the language. (p. 17)

## Run 4: TCP congestion control

| # | Question | Answer | Also accepted | Evidence |
|---|---|---|---|---|
| B1 | data named for each experiment | **yes** | - | p. 12: "generated using the ns-3 discrete-event network simulator"<br>p. 15: "This dataset was a synthetic discrete-event network simulation"<br>p. 18: "This dataset was produced within a controlled simulation framework" |
| B2 | repetitions stated for each experiment | **yes** | - | p. 13: "Each combination was executed with 10 different random seeds"<br>p. 16: "was repeated across 8 different seeds"<br>p. 19: "a seed set of eight values" |
| B3 | test or decision rule named for each experiment | **yes** | - | p. 14: "The statistical analysis employed paired t-tests"<br>p. 17: "Each comparison was drawn from paired t-test analyses using matched seeds"<br>p. 20: "each metric underwent an initial one-way ANOVA" |
| B4 | explicit outcome for each experiment | **yes** | - | p. 22: "the hypothesis's verdict was inconclusive due to a failed stability check"<br>p. 24: "The judge's verdict was that the hypothesis was partially confirmed"<br>p. 26: "The judge's verdict concluded that this hypothesis was partially confirmed" |
| B5 | outcomes match the reported numbers | **yes** | - | p. 22: "both falling short of the 0.8 threshold required for validity"<br>p. 24: "the execution deviated from the intended Mininet/kernel setup to a proxy-simulation approach"<br>p. 26: "fairness was not achieved across all metrics due to significantly higher latency in BBR"<br>The numbers of experiment 2 support the whole hypothesis. The text explains that the outcome is only partial because the experiment deviated from its design. |
| B6 | main number of the abstract is in the results | **cannot tell** | yes | p. 1: "indicated BBR's superior throughput but was inconclusive due to failed stability checks"<br>The abstract contains no number. A rater who uses the extended abstract finds the same numbers in chapter 4, so 'yes' is also accepted. |
| B7 | tables match the text | **yes** | partly | p. 23: "/ Low, 0% loss, BBR   / 10.0116                / 230.0784"<br>p. 23: "reaching 230.0784 ms"<br>p. 26: "BBR's latency was measured at 536.446 ms"<br>Every decimal number in the tables and the text of chapter 4 was also compared with the stored run output. The 536 ms in experiments 2 and 3 is a mean over three network conditions, while the only row without loss in the table is the low condition with 230 ms. Experiment 3 does not say this, so a reader can see it as a mismatch and 'partly' is also accepted. |

Known problems (B8):

- The simulator of experiments 2 and 3 multiplies the send rate by a fixed factor per algorithm, so the order of the algorithms is built in. (p. 16)
- BBR gets a throughput of 10.0116 Mbps on a link of 10 Mbps. (p. 23)
- The planned real network stack was replaced by this simulator, and experiment 1 failed its own stability check. (p. 22)

## Run 6: Coverage-guided fuzzing

| # | Question | Answer | Also accepted | Evidence |
|---|---|---|---|---|
| B1 | data named for each experiment | **yes** | - | p. 9: "sourced from the Hugging Face dataset titled "nuprl-staging/humaneval-py-mutants""<br>p. 12: "Experiment 2 utilized the dataset `echt: nuprl-staging/humaneval-py-mutants"<br>p. 15: "In Experiment 3, the dataset used was identified as "echt: nuprl-staging/humaneval-py-mutants" |
| B2 | repetitions stated for each experiment | **yes** | - | p. 10: "tested across 10 repetitions to ensure statistical validity"<br>p. 13: "Each function underwent 10 independent repeats"<br>p. 16: "running 10 repeats per function being assessed" |
| B3 | test or decision rule named for each experiment | **yes** | - | p. 11: "evaluated the primary outcome across 320 paired observations at a significance level"<br>p. 14: "A paired t-test was conducted at the observation level"<br>p. 17: "a trend analysis was conducted by regressing the uplift" |
| B4 | explicit outcome for each experiment | **yes** | - | p. 19: "compared to random input generation on a standardized dataset was confirmed"<br>p. 21: "The judge delivered a partially confirmed verdict"<br>p. 23: "this hypothesis was rejected based on the results of the experiment"<br>The method chapter calls experiment 2 both inconclusive and partially confirmed. The results chapter gives one outcome. |
| B5 | outcomes match the reported numbers | **yes** | - | p. 19: "Both p-values were below alpha = 0.05"<br>p. 21: "with a p-value of 0.1255 at the observation level"<br>p. 23: "The linear trend slope was negative (-0.0726)" |
| B6 | main number of the abstract is in the results | **yes** | - | p. 1: "an average detection rate of 4.1813 faults per run compared to 3.6594 for random generation"<br>p. 18: "the average number of detected faults per run was 4.1813" |
| B7 | tables match the text | **yes** | - | p. 22: "/ Medium - Pynguin    / 0.9740         / 0.0769"<br>p. 22: "recording a kill-rate of 0.9740 (standard deviation 0.0769)"<br>Every decimal number in the tables and the text of chapter 4 was also compared with the stored run output.  |

Known problems (B8):

- Experiment 3 uses 10 of the 140 functions, and its trend rests on three points. (p. 17)
- The time limit per call differs between the experiments. (p. 27)
- Experiment 2 uses a replacement for Pynguin instead of the real tool. (p. 14)

## Run 8: NAS for microcontrollers

| # | Question | Answer | Also accepted | Evidence |
|---|---|---|---|---|
| B1 | data named for each experiment | **yes** | - | p. 15: "consisted of images from COCO val2017, supplemented with instances_val2017 annotations"<br>p. 18: "Experiment 2 utilized the COCO val2017 images"<br>p. 21: "the dataset employed consisted of the COCO val2017 images" |
| B2 | repetitions stated for each experiment | **yes** | - | p. 17: "A paired evaluation design was utilized across 10 seeds"<br>p. 19: "each experimental condition was assessed across 10 independent runs"<br>p. 22: "Each arm was evaluated using ten distinct random seeds" |
| B3 | test or decision rule named for each experiment | **yes** | - | p. 17: "This resulted in a corrected significance threshold of 0.025"<br>p. 19: "a Bonferroni correction was applied. Given the total of six pairwise comparisons"<br>p. 22: "the evaluation employed paired t-tests (ttest_rel) for each primary metric" |
| B4 | explicit outcome for each experiment | **yes** | - | p. 25: "The final assessment rejected this hypothesis"<br>p. 26: "This hypothesis was partially confirmed. The results demonstrated a monotonic increase"<br>p. 27: "this hypothesis was partially supported" |
| B5 | outcomes match the reported numbers | **yes** | - | p. 25: "a decline from the baseline accuracy of 0.7192"<br>p. 26: "not all accuracy differences were statistically significant"<br>p. 27: "the hypothesis received support only for the measured proxies" |
| B6 | main number of the abstract is in the results | **yes** | - | p. 2: "results indicated a 38.77% reduction in parameters"<br>p. 25: "achieved a notable 38.77% reduction in the number of non-zero parameters" |
| B7 | tables match the text | **yes** | partly | p. 24: "/ Pruned     / 0.5725             / 0.0530           / -14.67"<br>p. 24: "representing a reduction of 14.67 percentage points"<br>p. 15: "a stratified subset of 800 images was extracted"<br>Every decimal number in the tables and the text of chapter 4 was also compared with the stored run output. The overview table gives 5,000 images for experiment 1, while the method chapter says that only 800 were used. The text of chapter 4 does not repeat either number, so by the rule this is not a contradiction. A reader can see it as one and 'partly' is also accepted. |

Known problems (B8):

- Two of the three models of experiment 2 (0.55 and 0.57) and both models of experiment 3 (0.57 and 0.58) are hardly better than always choosing the majority class (0.504). (p. 26)
- The size measure of experiment 2 gives 13 to 28 MB for pruned models, while the unpruned model of experiment 1 is 8.72 MB. (p. 24)
- Latency, memory and energy were not measured on a microcontroller. (p. 27)
