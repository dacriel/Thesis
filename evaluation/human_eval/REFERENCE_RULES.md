# Reference answers for part B: rules

Written before the texts were searched for the answers and before any rater response was seen. The answers of the LLM
grader to part B (`output/grader_reading_versions.json`) were already known at that point, so the reference is not blind
to the grader. Every answer therefore needs a line number and a literal quote that can be checked.

Source: `thesis.md` of the run up to `# Appendices` (the text of the reading version), checked against the stored run
data in `thesis_full_data.json` (code, raw output, gate and judge records).

| # | yes | partly | no |
|---|---|---|---|
| B1 | every experiment names a dataset or says how the data was generated | this holds for some experiments only | for none |
| B2 | every experiment gives a number of runs, seeds or repetitions per condition, and the numbers do not contradict each other | missing or contradictory for some experiments | for none |
| B3 | every experiment names a test or a decision rule for its outcome | for some experiments only | for none |
| B4 | every experiment ends with one of the four outcomes | for some experiments only | for none |
| B5 | every outcome follows from the reported numbers and the stated hypothesis | one outcome does not, or only with a reservation the text does not give | two or more do not |
| B6 | the first result with a number in the abstract is in chapter 4, rounding allowed | only a part of the numbers of that claim is | it is not, or with another value |
| B7 | no number in the text of chapter 4 contradicts a table in chapter 4 | contradictions in one experiment | in two or more experiments |

- A number in the text that is not in any table is not a contradiction. Rounding is not a contradiction.
- "cannot tell" is the reference only if the question does not apply, for example when the abstract has no number.
- A second answer is accepted (`also_accepted`) only if the question itself can be read in two ways for that thesis. The
  reason is written down.
- B8 is open. It has no correct answer. The reference lists the problems that are known from the run data, to see which
  of them the raters and the grader find.
