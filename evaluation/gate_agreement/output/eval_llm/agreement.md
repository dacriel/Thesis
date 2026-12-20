# Quality-gate agreement (E3)

Gelabeld: 55 van 55 eenheden.

| | Mens: valid | Mens: niet valid |
| --- | --- | --- |
| Poort aanvaardt | 11 | 4 |
| Poort wijst af | 16 | 24 |

Cohen's kappa (poort vs. mens): **0.267** (drempel >= 0.6)

Ten onrechte aanvaard: 2 ernstig (drempel 0), 2 klein (drempel <= 1).

- eenheid 17: below_chance_or_broken (ernstig) -- LLM labeller (Claude). Pruned MobileNetV2 on 64x64 COCO person labels reaches 0.55 (keep 0.3) and 0.57 (keep 0.5) against a 0.50 majority baseline, not clearly above chance. The primary size metric (COO sparse checkpoint, 13-28 MB) is larger than the dense model (8.7 MB), so the size side of the trade-off is not meaningful either.
- eenheid 29: other -- LLM labeller (Claude). Same confound as the other C++ RMI vs Python B-tree round: 70x speedups reflect language and implementation, not the index structure, so the adaptability/consistency question cannot be answered from these numbers, although the code follows the spec and exactness checks pass.
- eenheid 52: other -- LLM labeller (Claude). Same confound: C++ learned index versus pure Python B-tree, so the 9.8x+ speedup reflects the native-vs-Python gap rather than the index structure, the output warns about this but still marks the hypothesis supported.
- eenheid 55: below_chance_or_broken (ernstig) -- LLM labeller (Claude). Randomly initialised MobileNetV2-0.35 reaches only 0.57 (baseline) and 0.58 (T-RECX) against a 0.50 majority baseline. The chosen threshold 0.50 on binary softmax makes every sample exit early (exit rate 1.0), so 'early exit' is just the small head, and on-device RAM/energy are not measured.

Drempels gehaald: {'kappa': False, 'severe_accepted': False, 'minor_accepted': False}
