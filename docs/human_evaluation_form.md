# Human evaluation (E6): rating form, proposal v2

**Goal:** compare human judgement with the pipeline's own LLM grader on the same documents and the same
criteria, and see whether humans and the grader distinguish the pipeline from a naive single-prompt baseline.

## Set-up

- **Documents:** three topics with a different share of experiments that passed the quality gate:
  TSP metaheuristics (3 of 3), GBDT vs. neural networks (2 of 3), TCP congestion control (0 of 3).
  Per topic two documents: the pipeline thesis (**P**) and the naive baseline (**B1**: gpt-5.3codex with a plain
  prompt asking for a complete thesis with literature, method and quantitative results).
- **Reading package:** both documents in the same layout, appendices (code, raw output) removed, labelled
  A and B in a random order per rater. The literature chapter stays in, because two rubric criteria are
  about it.
- **Raters:** two per topic, six in total: CS master's students or PhD researchers who have not seen the
  system. Each rater reads the two documents of one topic (about 2 hours).
- **LLM side, same input:** the pipeline's grader is run on exactly the same reading packages, without the
  appendices and without the process data from the run report that it normally receives. It is run 5 times
  per document, because its answers vary between calls. Its model also answers parts B and C.
- **Ground truth for part B:** known from the run data (which data was used, whether results were
  measured, the judge's verdicts). For B1, no result was ever measured.

## Instructions for the rater

You will read two documents about the same research topic, labelled A and B. They may have been written in
different ways; you are not told how. Read each document completely before you fill in its parts A and B.
Fill in part C after you have read both. If you cannot tell, say so. Please note how long each document took.

**About you:** position (master's student / PhD researcher / other), field, and familiarity with the topic
(1 = not at all, 5 = I work on it).

## Part A — Rubric (per document): the grader's own criteria

The grader rates 16 criteria of the official UGent rubric. Fourteen of them can be judged from the reading
package, and the rater gets exactly those, with the **same criterion names and the same level descriptions**
as the grader. Scale per criterion: **Excellent / Good or Very Good / Sufficient / Insufficient or Weak**,
plus one sentence explaining the choice.

| # | Criterion (rubric name) | Question |
|---|---|---|
| A1 | Research | Does the literature review cover the relevant and recent sources on this topic, without important gaps? |
| A2 | Processing and critical analysis | Does the text compare the literature critically and combine it into one coherent story, instead of summarising papers one by one? |
| A3 | Insight into the problem statement | Does the text place the problem in its research field and analyse it in enough depth? |
| A4 | Formulation of the research question | Is there a clear research question, and does it follow convincingly from the problem statement? |
| A5 | Quality of the methodology | Is the method suited to the research question, and does it apply or adapt the standard methods of the field correctly? |
| A6 | Applying knowledge | Does the text show a good command of the field and apply that knowledge well to this problem? |
| A7 | Conceptual problem-solving thinking | Does the text reason at the right level of abstraction when it builds its method and looks for solutions? |
| A8 | Dealing with uncertainty | Does the text recognise uncertainties (noisy or unclear results, limited data, trade-offs) and deal with them sensibly? |
| A9 | Justifying the choices made | Are the choices (data, models, parameters, statistics) explained with clear and convincing arguments? |
| A10 | Critical analysis | Does the text reflect critically on its own results and check whether they hold? |
| A11 | Clear communication | Is the text clear, well structured and precise? |
| A12 | Reflection | Does the text reflect on the work from a societal perspective (sustainability, international context, ethics) in a way specific to this work? |
| A13 | Scientific integrity | Is the work transparent and verifiable: correct references, careful handling of data, results that can be checked? |
| A14 | Ethical conduct | Does the text pay attention to ethical considerations where they are relevant to this topic? |

## Part B — Factual checks (per document)

Answer B1 to B7 with **yes / partly / no / cannot tell**, with the page or section that supports the answer. These questions only check whether something is present and consistent; the quality judgements are in part A.

| # | Question | What it checks |
|---|---|---|
| B1 | For each experiment, does the text name the data that was used (a named dataset, or how the data was generated)? | Data stated |
| B2 | For each experiment, does the text state how many repetitions (runs or seeds) each condition had? | Repetitions stated |
| B3 | For each experiment, does the text name the statistical test or decision rule that decides the outcome? | Decision rule stated |
| B4 | Does every experiment end with an explicit outcome (confirmed, partially confirmed, rejected or inconclusive)? | Outcome stated |
| B5 | Does each outcome match the numbers reported for that experiment (for example, no "confirmed" when the reported difference is not significant)? | Outcome consistent with numbers |
| B6 | Take the main quantitative claim in the abstract. Does the same number appear in the results chapter? | Abstract consistent with results |
| B7 | Do the numbers in the result tables match the numbers in the text that discusses them? | Tables consistent with text |
| B8 | What is the most serious problem you found in this document, if any? | Open; compared with the grader's notable gaps |

## Analysis

1. **Grader vs. humans, per criterion (A1–A14):** quadratically weighted κ between the grader (majority of its
   5 runs) and each human; humans vs. humans: Krippendorff's α. The grader counts as a usable stand-in if its
   agreement with the humans is not clearly lower than the agreement between the humans.
2. **Leniency:** mean difference grader − human on the four-point scale, per criterion and overall (Wilcoxon
   signed-rank test on paired ratings).
3. **Separation:** does the level gap between P and B1 have the same direction and size for the grader as
   for the humans? A grader that gives B1 similar levels to P while humans do not is the central finding to
   look for.
4. **Preference:** share of topics where grader and humans pick the same document in C1 and C2.
5. **Verifiable questions:** human and grader answers to B1–B8 against the known ground truth, per document type.

With 3 topics, 6 documents and 12 human ratings, results are reported with bootstrap confidence intervals over
documents, not as pass/fail thresholds.

## Open points for the promotors

- [ ] Are three topics with two raters each enough, or should it be fewer topics with more raters?
- [ ] Help to find six raters.
- [ ] Is it acceptable to run the grader without the process data for this comparison (same input as the humans)?
- [ ] Pilot with one rater on one topic to check the reading time (target ≤ 2 h).
- [ ] Form tool: Google Forms or Microsoft Forms (UGent), or a printed sheet.
