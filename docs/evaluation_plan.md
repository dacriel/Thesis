# Evaluation plan: autonomous research pipeline

28 October 2026 · Living version: https://claude.ai/artifact/1ARar3TChF3eUZT8HLWxas

The thesis succeeds if five pre-registered evaluations show that the system's output is truthful, its experiments are valid, and its own checks are what keep them that way, at an affordable cost.

## At a glance

Three claims carry the thesis: (1) the output is truthful, (2) the experiments are valid, (3) the built-in checks cause this. Each evaluation tests one claim against a threshold fixed before any evaluation run.

| # | Evaluation | Claim | Main metric | Pass threshold | Cost |
| --- | --- | --- | --- | --- | --- |
| E1 | Grounding audit | 1 Truthful | Share of result numbers traceable to code/output; references that exist | ≥ 95% of discriminative result numbers; 0 non-existent references; ≥ 85% sampled claims supported | ~€0 |
| E2 | Baseline comparison | 1 + 2 | E1 metrics and rubric grade, pipeline vs. two single-prompt baselines | Pipeline better than both baselines on every E1 metric | < €2 |
| E3 | Quality-gate agreement | 2 Valid | Cohen's κ between gate and human label; flawed experiments accepted | κ ≥ 0.6; 0 severe flaws accepted | €0 (my time) |
| E4 | Fault injection | 3 Checks work | Detection rate per planted fault | 100% deterministic checks; ≥ 80% LLM-judged checks | €2–5 |
| E5 | Process, cost, time | Practical | Completion rate; cost and wall-clock per run | ≥ 7 of 8 runs complete; median ≤ €10 and ≤ 12 h per run | €40–65 (the runs) |

A missed threshold is reported as a finding with its cause, not hidden; the thresholds judge the claims, not whether the thesis is worth submitting.

## Ground rules

All evaluations run on one frozen version and one fixed topic set, so results cannot be tuned after the fact.

- **Frozen version.** After one validation run, the code is tagged `architecture-v1`. Only crash fixes are allowed after that; each is logged with its effect.
- **Thresholds fixed now.** The thresholds in this plan are fixed before the first evaluation run and are not changed afterwards.
- **Separate topics.** The pipeline was developed on "data augmentation for image classification with limited data". That topic is used for the validation run only, never for evaluation, to avoid testing on the training set.
- **Evaluation topics.** The eight topics in the next section, one per CS area. One of them continues the edge-device direction agreed with the promotors in September.
- **Same set everywhere.** E1, E2 and E5 use all eight runs; E3 and E4 reuse their experiments and checkpoints, so no extra full runs are needed.

## Evaluation topics

The evaluation uses eight topics from eight areas of computer science, so that success cannot be explained by the one area the pipeline was developed on. Each topic names a method family, a task and a condition, the same level of detail as the development topic.

**Selection criteria**

1. **Spread:** one topic per CS area; half of them are not machine learning, because the pipeline was developed on an ML topic.
2. **Specific:** method family + task + condition, so that the research programme can derive 2–3 testable hypotheses.
3. **Runs in the sandbox:** CPU only (2 cores, 2 GB, no GPU), results within hours.
4. **No downloads:** data is synthetic, built into scikit-learn, or preinstalled in the sandbox (MNIST, Fashion-MNIST, CIFAR-10). Failed dataset downloads caused several earlier failures; this removes that cause from the evaluation.
5. **Literature exists:** each topic has well-known standard works, so the literature stage and E1 have something to verify.
6. **New to the pipeline:** none was used during development. One exception on purpose: topic 8 was run in September with the old architecture, which allows a same-topic comparison of old and new.

| # | CS area | Topic (as given to the pipeline) | Data | Anchor works | Risk |
| --- | --- | --- | --- | --- | --- |
| 1 | Algorithms and data structures | Probabilistic data structures for membership and cardinality estimation: accuracy–memory trade-offs of Bloom filter variants and HyperLogLog on streaming data | Synthetic streams | Bloom 1970; Flajolet et al. 2007 | Low |
| 2 | Combinatorial optimisation | Metaheuristics for the travelling salesman problem on random Euclidean instances: simulated annealing, genetic algorithms and ant colony optimisation under equal compute budgets | Generated instances | Dorigo & Gambardella 1997 | Low |
| 3 | Data management | Learned index structures versus B-trees for in-memory range lookups on synthetic key distributions | Generated keys | Kraska et al. 2018 | Low |
| 4 | Computer networks | TCP congestion control (Reno, CUBIC, BBR) under varying bandwidth-delay products and random loss: a discrete-event simulation study | Simulation | Ha et al. 2008; Cardwell et al. 2016 | Medium: simulator built from scratch |
| 5 | Security and privacy | Loss-based membership inference attacks against image classifiers trained on small datasets: the effect of overfitting, weight decay and label smoothing | MNIST, Fashion-MNIST | Shokri et al. 2017; Yeom et al. 2018 | Medium: many models on CPU |
| 6 | Software engineering | Coverage-guided versus random input generation for detecting seeded faults (mutants) in Python functions | Generated programs and mutants | Jia & Harman 2011; Böhme et al. 2016 | Medium: test harness built from scratch |
| 7 | Machine learning | Gradient-boosted trees versus neural networks on small tabular datasets | scikit-learn built-in datasets | Grinsztajn et al. 2022 | Low |
| 8 | Embedded ML (promotor direction) | Neural architecture design for image classification on resource-constrained microcontrollers | CIFAR-10, MNIST | Lin et al. 2020 (MCUNet) | Low; September run for comparison |

**Why eight:** one run per area; about 20 experiment rounds for E3; about €40–65 at €5–8 per run. With eight runs, the E5 threshold becomes ≥ 7 of 8 complete.

**Left out on purpose:** human–computer interaction (needs participants), operating systems and compilers (need kernel or root access the sandbox does not give), and graphics (needs a GPU). The development topic (data augmentation) is used for the validation run only.

## E1 — Grounding audit

**Question:** can every result number and every citation in a generated thesis be traced to something real?

**Method**

1. Numbers: take every result-bearing number in the thesis (decimals, percentages, p-values; not years, section numbers or small counts) and look it up in that run's experiment outputs, code and specification.
2. References: look up every bibliography entry in OpenAlex on title, first author and year.
3. Claims: draw 30 random sentences that cite a source per thesis. I judge each against the cited paper's abstract or extract: supported, partly supported, or not supported.

**Pass:** ≥ 95% of discriminative result numbers traceable (see the note below); 0 references that do not exist; ≥ 85% of sampled claims supported or partly supported, and ≤ 5% not supported.

**Chance level.** One experiment's output easily holds over 10,000 numbers (per run, per epoch), so a number like 0.42 nearly always appears somewhere by chance: measured on the 26 October run, about 99% for two-decimal values and about 70% for three. The audit therefore estimates, per number, how often a random number of the same format would match, and applies the threshold only to discriminative numbers (chance ≤ 20%). Positive control: of deliberately altered discriminative numbers, 14.5% still matched; of the real ones, 100%.

**Already built:** number matching against outputs (`NumberIndex` in `fact_sheet.py`); OpenAlex matching on title, author and year (`openalex.py`, `compare_baseline.py`); the evidence table per literature chapter.

**Built (28 Oct):** `evaluation/grounding_audit/audit_thesis.py` writes the number report (with chance levels), the reference report and a claim-sampling sheet (CSV) per run, and scores the sheet once labelled. Tested on the 26–27 October run: 0 untraceable numbers, 24 of 25 references verified (1 is a figure caption, not a paper).

## E2 — Baseline comparison

**Question:** does the pipeline produce something a single prompt to a strong model cannot?

**Method:** on the same eight topics, generate a thesis-length text with two baselines and put them through the same E1 audit and the same rubric grader.

- **B1, naive:** gpt-4o with a plain prompt, as an inexperienced user would ask it (the existing prompt).
- **B2, careful:** gpt-5.5 with a careful prompt: same thesis structure, instructed not to invent results or references and to state what it cannot know. This answers the obvious objection that B1 is a straw man.

**Pass:** the pipeline scores better than both baselines on every E1 metric. Expected: the baselines cannot run code, so their result numbers are not traceable by construction.

The rubric grade is reported but has no threshold. If a fluent baseline outscores the pipeline despite invented results, that is itself a finding about LLM graders, discussed with E3.

**Already built:** `compare_baseline.py` (B1 generation, reference checking in OpenAlex) and the grader `grade_thesis.py`.

**To build:** add B2 and the thesis-structure prompt; run the E1 audit and the grader on both baselines. About half a day; under €2.

## E3 — Quality-gate agreement

**Question:** when the judge and quality gate accept or reject an experiment, would a careful human agree?

**Method**

1. Sample about 20 experiments: those from the eight evaluation runs, plus earlier runs since the agent executor (October), including the three undertrained experiments of 26 October.
2. For each, a blind labelling sheet shows the specification, the code, a summary of the output and the convergence data, but not the gate's verdict.
3. I label each experiment valid or not valid, with the main flaw (did not run, leakage, too few seeds, undertrained, wrong statistics, other).
4. Then compare with the gate's decision. If possible, a second person labels a subset of 10, to measure agreement between humans as well.

**Pass:** Cohen's κ ≥ 0.6 between gate and human; 0 experiments with a severe flaw (did not run, leakage, undertrained) accepted; at most 1 with a minor flaw.

**Already built:** all verdicts, convergence summaries and quality-loop rounds are stored per experiment in `outputs/interpretation/` and `outputs/execution/`.

**Built (28 Oct):** `evaluation/gate_agreement/make_sheets.py` writes the blind sheets and a labels file; `score_agreement.py` computes κ, the confusion table and wrongly accepted flaws. The October runs give only 4 experiment rounds so far, so most of the ~20 must come from the evaluation runs.

## E4 — Fault injection

**Question:** do the built-in checks actually catch the errors they were built for?

**Method:** plant one known fault at a time into a saved stage of an evaluation run and rerun only that stage from its checkpoint. LLM-judged probes are repeated 5 times because the judge is not deterministic; deterministic probes once per evaluation topic.

| Stage | Planted fault | Check expected to catch it | Kind |
| --- | --- | --- | --- |
| Literature | Non-existent seminal work in the outline | OpenAlex verification of seminal works | Deterministic |
| Research programme | Citation that is not in the evidence table | Citation check | Deterministic |
| Experiment | Training stops at the epoch cap for most runs | Convergence check | Deterministic |
| Experiment | Baseline below chance level | Sanity rule in the quality gate | Deterministic |
| Experiment | Test data used for training or model selection | Judge | LLM |
| Experiment | A single seed where the design asks for several | Judge | LLM |
| Writing | A number in a fact sheet that is not in the output | Number verification | Deterministic |
| Writing | A citation key that is not in the evidence table | Section checks | Deterministic |
| Writing | Hypothesis called confirmed while the judge rejected it | Verdict check and claim check | Deterministic + LLM |

**Pass:** 100% detection for deterministic checks; ≥ 80% for LLM-judged checks. Each miss is analysed in the discussion.

**Already built:** checkpoints per stage, the testbench (`tests/testbench/`) and the offline tests that already call these checks one by one.

**To build:** `tests/fault_injection/`: one harness that loads a checkpoint, applies a probe, reruns the stage and records caught or missed. About 1–1.5 days; €2–5 for the LLM-judged probes.

## E5 — Process, cost and time

**Question:** does the frozen system finish reliably, and is it affordable?

**Method:** one full run per evaluation topic (eight runs), at most two per day: one daytime, one overnight. Every run is measured mechanically from its run report; no LLM judgement is involved.

- Completion: complete (graded thesis), partial, or failed, with the cause of every non-complete run.
- Experiments: number per run, share accepted by the quality gate, design revision rounds, quality-loop rounds, director decisions.
- Cost in euro per run and per stage (the built-in cost meter), and wall-clock time per run and per stage.

**Pass:** ≥ 7 of 8 runs complete; median cost ≤ €10 per run; median wall-clock ≤ 12 hours per run.

**Already built:** `evaluate_pipeline_runs.py` (completion and process metrics), the cost meter and per-stage timing in every run report.

**Built (28 Oct):** `evaluate_pipeline_runs.py` now reports completion with causes, cost per run and per stage type, wall-clock time (correct for resumed runs), director decisions and undertrained experiments, and checks the thresholds. `--since` and `--evaluation-topics` restrict it to the evaluation runs.

## Schedule and budget

All evaluation work fits in three weeks and about €50–80, leaving weeks 4–6 for writing.

1. **Week 1 (28 Oct – 3 Nov):** validation run on the development topic, crash fixes, tag `architecture-v1`. Build the E1, E3 and E5 tooling (no API cost).
2. **Week 2 (4 – 10 Nov):** eight evaluation runs, at most two per day (one daytime, one overnight). Baselines (E2) and fault injection (E4) during the day, from the checkpoints.
3. **Week 3 (11 – 17 Nov):** E1 claim labelling, E3 blind labelling, all analyses, figures and tables for the results chapter.

| Item | Estimated cost |
| --- | --- |
| Validation run (development topic) | €4–6 |
| Eight evaluation runs (E5, data for E1/E3/E4) | €40–65 |
| Baselines (E2) | < €2 |
| Fault injection (E4) | €2–5 |
| E1, E3 | €0 |
| **Total** | **€46–78** |

Extensions if time and budget allow: an ablation of the writing checks on two existing runs (about €2), a blind human rating of pipeline vs. baseline theses, and three repeated runs of one topic to measure consistency (about €15–25).

## Open questions for the promotor

- [ ] Is this set of eight topics acceptable, or should more of them follow the edge-device direction?
- [ ] Are the thresholds acceptable, in particular κ ≥ 0.6 for E3 and ≥ 95% traceable discriminative numbers for E1?
- [ ] Are eight runs enough for E5, or should the budget go to more topics instead of the extensions?
- [ ] Can someone besides me label 10 experiments for E3, so that agreement between humans is measured too?
- [ ] Is a careful prompt to a strong model (B2) the baseline the jury would expect, or is another baseline needed?
