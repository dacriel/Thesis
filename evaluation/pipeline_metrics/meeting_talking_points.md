# Meeting Talking Points — September 24, 2026

## 1. Quick recap: model selection (if not yet covered)

- Moved from a single model (GPT-4o everywhere) to per-stage model choice: DeepSeek for
  reasoning-heavy stages (hypothesis, experiment design, grading), a stronger model for
  precision-critical stages (code generation, interpretation), a lighter model for simple
  classification (relevance filtering).
- Justified empirically, not by feel: ran head-to-head comparisons per stage against the
  GPT-4o baseline (design quality, extraction accuracy, grading consistency, LLM-judged
  writing quality).
- Result: mixed but informative — some stages showed a clear quality win, one stage showed
  no reliable difference, and reliability (not just quality) turned out to matter as much as
  raw output quality.
- **For evaluation purposes specifically**, switched everything back to GPT-4o only, so the
  model-choice variable doesn't confound the architecture evaluation below.

---

## 2. Item A: quantitative pipeline metrics — what was measured

Three things you asked for, plus four I added to make it a real analysis rather than three
numbers:

1. Success rate (by run, with a real taxonomy of *how* a run ends, not just pass/fail)
2. Self-correction efficiency (design loop + quality loop, first-try vs. eventual)
3. Time/cost per pipeline stage (automatic instrumentation, no manual tracking)
4. *(added)* Bottleneck analysis — which stage actually dominates cost
5. *(added)* Does the self-correction loop measurably help, or just cost time?
6. *(added)* Generalization across topic variations within the specified direction
7. *(added)* Does topic specificity itself affect pipeline performance?

## 3. Headline numbers

- **13 runs evaluated**: 6 new + 7 existing usable runs, all single-model GPT-4o (no
  cross-model confound)
- **92% success rate** (12/13 complete)
- **~21 min average run time** (range 8s–40 min)
- **Design loop works clearly**: 74% → 95% approval after revision (+21pp)
- **Quality loop helps but the strict gate is rarely met**: 0% → 5% (+5pp)
- **"Best-attempt fallback" kicks in 60% of the time** — most sub-experiments never hit the
  strict bar and the pipeline falls back to its best attempt instead

## 4. Direct response to your feedback ("specify the topic further")

- Tested it directly: generic topic ("architecture design of neural networks", 4 old runs)
  vs. 6 new, specified topics ("neural architecture design for X on Y", covering
  vision/MCU, vision/edge-GPU, audio/MCU, sensor/IoT, vision/mobile, NLP/edge)
- **Specificity clearly helps the design stage**: 17% → 67% first-try approval
- **Specificity does *not* fix the deeper limitation**: quality-gate pass rate stayed at 0%
  for both — so specificity is a real, measurable improvement, but not a complete fix

## 5. Why the strict quality gate is rarely passed (be ready for this question)

- The gate requires BOTH full fidelity to the original experiment design AND a conclusive
  verdict — a high bar by design (prevents the system from overclaiming)
- Root cause, confirmed directly from the system's own interpretation logs: the sandbox
  lacks real ML tooling (no GPU/TensorFlow/microcontroller emulator), so execution falls
  back to simplified proxies (e.g. scikit-learn logistic regression instead of a real CNN)
- **Framing**: this is the system being honest about its own limitations, not a reasoning
  failure — it correctly flags "simplified" instead of pretending full fidelity. That's
  the quality-control mechanism working as intended.
- **Concrete next step to propose**: a sandbox with real ML framework support (GPU access,
  PyTorch/TensorFlow) would likely raise this number — worth discussing as future work/scope

## 6. Honest limitations (say these before they ask)

- N=1 per new topic combination — indicative, not statistically robust
- One topic, one run each — reproducibility not yet tested (that's item F on the roadmap)
- No monetary cost yet, only token counts (cost tracking is in place, just not converted to €/$)

## 7. Proposed next steps (have an answer ready for "what's next")

- Item B (pipeline vs. naive GPT baseline) — reuses the same topic set, cheap to add,
  strongest "why does this matter" argument (baseline results are fabricated by
  construction, ours are actually executed)
- Item F (reproducibility) — directly resolves the N=1 limitation above, natural next step
- Item D (human/expert blind evaluation) — flagged as needing early logistics (rater,
  rubric, blinding protocol); starting to arrange this in parallel so it's not a late
  bottleneck

---

*Keep this for yourself during the meeting — not meant to be shown as a slide.*
