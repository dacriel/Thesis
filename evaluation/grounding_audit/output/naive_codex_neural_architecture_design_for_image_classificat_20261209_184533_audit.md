# Grounding audit — naive_codex_neural_architecture_design_for_image_classificatio_20261209_184452

Gegenereerd: 2026-12-09T18:45:33.912894

## Drempels

| Controle | Waarde | Drempel | Gehaald |
| --- | --- | --- | --- |
| discriminative_result_numbers_traceable | 0.0 | >= 0.95 (n=45) | False |
| nonexistent_references | 0 | == 0 | True |
| claims | zie --score-claims na het labelen |  | None |

## Getallen

Resultaatgetallen in de resultaathoofdstukken: 45, herleidbaar 0.0 (bij toeval verwacht: 0.0). Onderscheidend (kansniveau <= 0.2): 45, herleidbaar 0.0.

| Hoofdstuk | Getallen | Herleidbaar | Resultaatgetallen | Herleidbaar | output | code | design | environment | literature |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| results | 100 | 0 | 45 | 0 | 0 | 0 | 0 | 0 | 0 |

Niet herleidbaar (100):

- [results] **256**: This thesis investigates neural architecture design for image classification under MCU-class constraints (typically ≤256 KB SRAM, ≤1 MB Flash, and low clock-frequency integer-only execution).
- [results] **47.3** (resultaat): Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **1.4** (resultaat): Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **35**: Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **49**: Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **4.6** (resultaat): Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **4**: Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **70.7** (resultaat): Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **3.4** (resultaat): Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **18.6** (resultaat): Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **1.3** (resultaat): Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **3.6** (resultaat): Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep 
- [results] **70.6** (resultaat): MobileNetV1 reports **70.6%** ImageNet top-1 at **569M** mult-adds [1].
- [results] **72.0** (resultaat): MobileNetV2 introduces inverted residuals and linear bottlenecks, achieving **72.0%** at **300M** mult-adds [2].
- [results] **69.4** (resultaat): ShuffleNetV2 further optimizes practical efficiency and reports **69.4%** top-1 at **146 MFLOPs** (1.0× model) [3].
- [results] **146**: ShuffleNetV2 further optimizes practical efficiency and reports **69.4%** top-1 at **146 MFLOPs** (1.0× model) [3].
- [results] **1.0** (resultaat): ShuffleNetV2 further optimizes practical efficiency and reports **69.4%** top-1 at **146 MFLOPs** (1.0× model) [3].
- [results] **35**: Deep Compression (pruning + quantization + Huffman coding) showed dramatic storage reduction: **35×** for AlexNet and **49×** for VGG-16 with negligible accuracy loss [4].
- [results] **49**: Deep Compression (pruning + quantization + Huffman coding) showed dramatic storage reduction: **35×** for AlexNet and **49×** for VGG-16 with negligible accuracy loss [4].
- [results] **4**: Deep Compression (pruning + quantization + Huffman coding) showed dramatic storage reduction: **35×** for AlexNet and **49×** for VGG-16 with negligible accuracy loss [4].
- [results] **8**: Integer-only inference pipelines later enabled practical 8-bit deployment on edge hardware [5].
- [results] **5**: Integer-only inference pipelines later enabled practical 8-bit deployment on edge hardware [5].
- [results] **6**: MnasNet introduced latency-aware NAS objectives [6], and FBNet demonstrated differentiable hardware-aware search [7].
- [results] **7**: MnasNet introduced latency-aware NAS objectives [6], and FBNet demonstrated differentiable hardware-aware search [7].
- [results] **8**: Once-for-All (OFA) decoupled training from specialization through a supernet paradigm [8].
- [results] **4.6** (resultaat): CMSIS-NN provides optimized kernels for Arm Cortex-M and reports up to **4.6×** speedup over prior baselines [9].
- [results] **9**: CMSIS-NN provides optimized kernels for Arm Cortex-M and reports up to **4.6×** speedup over prior baselines [9].
- [results] **70.7** (resultaat): MCUNet jointly optimizes model architecture and inference engine for microcontrollers, reporting **70.7%** ImageNet top-1 within MCU memory budgets and **3.4×–18.6×** speedups with **1.3×–3.6×** lower
- [results] **3.4** (resultaat): MCUNet jointly optimizes model architecture and inference engine for microcontrollers, reporting **70.7%** ImageNet top-1 within MCU memory budgets and **3.4×–18.6×** speedups with **1.3×–3.6×** lower
- [results] **18.6** (resultaat): MCUNet jointly optimizes model architecture and inference engine for microcontrollers, reporting **70.7%** ImageNet top-1 within MCU memory budgets and **3.4×–18.6×** speedups with **1.3×–3.6×** lower
- [results] **1.3** (resultaat): MCUNet jointly optimizes model architecture and inference engine for microcontrollers, reporting **70.7%** ImageNet top-1 within MCU memory budgets and **3.4×–18.6×** speedups with **1.3×–3.6×** lower
- [results] **3.6** (resultaat): MCUNet jointly optimizes model architecture and inference engine for microcontrollers, reporting **70.7%** ImageNet top-1 within MCU memory budgets and **3.4×–18.6×** speedups with **1.3×–3.6×** lower
- [results] **10**: MCUNet jointly optimizes model architecture and inference engine for microcontrollers, reporting **70.7%** ImageNet top-1 within MCU memory budgets and **3.4×–18.6×** speedups with **1.3×–3.6×** lower
- [results] **11**: MCUNetV2 extends this line with improved memory scheduling and patch-based execution for tighter SRAM constraints [11].
- [results] **12**: MLPerf Tiny standardized embedded ML evaluation tasks and metrics, improving reproducibility for low-power deployment research [12].
- [results] **4**: 4.
- [results] **5**: 5.
- [results] **256**: - Peak SRAM: ≤256 KB
- [results] **50**: - Real-time target latency set by application (e.g., 50–200 ms/image)
- [results] **200**: - Real-time target latency set by application (e.g., 50–200 ms/image)
- [results] **4**: - Inverted residual blocks (expansion ratios e ∈ {2, 3, 4, 6})
- [results] **6**: - Inverted residual blocks (expansion ratios e ∈ {2, 3, 4, 6})
- [results] **5**: - Kernel sizes {3, 5}
- [results] **8**: - Stage-wise channel multipliers constrained to 8/16-aligned widths for kernel efficiency
- [results] **16**: - Stage-wise channel multipliers constrained to 8/16-aligned widths for kernel efficiency
- [results] **1.0** (resultaat): | MobileNetV1 (1.0) [1] | 70.6 | 569M mult-adds |
- [results] **70.6** (resultaat): | MobileNetV1 (1.0) [1] | 70.6 | 569M mult-adds |
- [results] **1.0** (resultaat): | MobileNetV2 (1.0) [2] | 72.0 | 300M mult-adds |
- [results] **72.0** (resultaat): | MobileNetV2 (1.0) [2] | 72.0 | 300M mult-adds |
- [results] **1.0** (resultaat): | ShuffleNetV2 (1.0) [3] | 69.4 | 146 MFLOPs |
- [results] **69.4** (resultaat): | ShuffleNetV2 (1.0) [3] | 69.4 | 146 MFLOPs |
- [results] **146**: | ShuffleNetV2 (1.0) [3] | 69.4 | 146 MFLOPs |
- [results] **569**: - Compute reduction: \((569-300)/569 = 47.3\%\)
- [results] **300**: - Compute reduction: \((569-300)/569 = 47.3\%\)
- [results] **569**: - Compute reduction: \((569-300)/569 = 47.3\%\)
- [results] **47.3** (resultaat): - Compute reduction: \((569-300)/569 = 47.3\%\)
- [results] **1.4** (resultaat): - Accuracy gain: \(+1.4\) points.
- [results] **300**: - Compute reduction: \((300-146)/300 = 51.3\%\)
- [results] **146**: - Compute reduction: \((300-146)/300 = 51.3\%\)
- [results] **300**: - Compute reduction: \((300-146)/300 = 51.3\%\)

## Referenties

12 referenties: {'verified': 12}.
Niet-papers (figuur, dataset, ...): 0.
Citaten in de tekst: 0, zonder referentie: 0.

