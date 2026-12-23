# Evaluation

One folder per part, with the same numbering as in the thesis. The scripts read the stored output of the eight
evaluation runs and write to their own `output/` folder. That data is on the branch `evaluation-data`, which contains
the same code as `master` plus the data.

| Folder | Part | Threshold |
|---|---|---|
| `grounding_audit/` | **E1** Grounding audit: are numbers, references and claims traceable? | ≥ 95% of the discriminative result numbers traceable, 0 non-existent references, ≥ 85% of the sampled claims supported or partly supported, ≤ 5% not supported |
| `gate_agreement/` | **E2** Gate agreement: does the quality gate agree with blind labels? | kappa ≥ 0.6, 0 severe flaws accepted, ≤ 1 minor flaw accepted |
| `fault_injection/` | **E3** Fault injection: are planted faults caught by the checks and by the judge? | 100% of the deterministic checks, ≥ 80% of the LLM checks |
| `pipeline_metrics/` | **E4** Process, cost and time | ≥ 7 of 8 runs complete, median ≤ €10 and ≤ 12 hours per run |
| `human_eval/` | **E5** Human evaluation: the grader on the same reading versions, and reference answers for part B | none |
| `human_check/` | Check of the LLM labels of E1 and E2 by the author, on a random sample | none |
| `ablation/` | Rewrites the theses with parts of the writing stage switched off | none |
| `grader_reliability/` | Repeatability and sensitivity of the grader | none |
| `model_comparison/` | Comparison of models per stage, from the development phase | none |
| `results_analysis/` | Collects the process data of the eight runs into one file for the results chapter | none |
| `figures/` | Draws the figures of the thesis | none |

`run_data.py` reads a run report (thesis, experiments, rounds) and is shared by the other scripts.

## Running

All commands start from the root of the repository, on the branch `evaluation-data`.

Without API calls:

```bash
python evaluation/results_analysis/collect.py
python evaluation/grounding_audit/audit_thesis.py --run "outputs/runs/<run>.json" --offline
python evaluation/gate_agreement/score_agreement.py evaluation/gate_agreement/output/eval_llm
python evaluation/fault_injection/text_faults.py
python evaluation/fault_injection/summarise_judge.py
python evaluation/pipeline_metrics/evaluate_pipeline_runs.py --since 2026-10-28 --evaluation-topics
python evaluation/human_eval/reference_part_b.py
python evaluation/human_check/score_human_check.py evaluation/human_check/labels_author.json
python evaluation/ablation/analyse_variants.py --offline
python evaluation/figures/make_results_figures.py
```

With API calls (paid):

```bash
python evaluation/fault_injection/text_faults.py --llm
python evaluation/fault_injection/judge_faults.py
python evaluation/ablation/run_ablation.py <run-id> --variant no_checks --grade
python evaluation/grader_reliability/grade_repeat.py
python evaluation/human_eval/grade_reading_versions.py
python evaluation/model_comparison/run_all_available_comparisons.py
```

## Discriminative numbers in E1

The output of one experiment easily contains more than 10,000 numbers. A number with two or three significant digits
(0.42 or 57.3) almost always occurs there by chance, so a plain share of traceable numbers says little. The audit
therefore estimates for every number how often a random number of the same format would be traceable. The threshold
applies only to the discriminative numbers, for which this chance is at most 20%.
