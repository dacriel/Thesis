# Grounding audit — naive_codex_Loss_based_membership_inference_attacks_against_sm_20261209_184003

Gegenereerd: 2026-12-09T18:44:40.617501

## Drempels

| Controle | Waarde | Drempel | Gehaald |
| --- | --- | --- | --- |
| discriminative_result_numbers_traceable | 0.0 | >= 0.95 (n=189) | False |
| nonexistent_references | 0 | == 0 | True |
| claims | zie --score-claims na het labelen |  | None |

## Getallen

Resultaatgetallen in de resultaathoofdstukken: 189, herleidbaar 0.0 (bij toeval verwacht: 0.0). Onderscheidend (kansniveau <= 0.2): 189, herleidbaar 0.0.

| Hoofdstuk | Getallen | Herleidbaar | Resultaatgetallen | Herleidbaar | output | code | design | environment | literature |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| results | 242 | 0 | 189 | 0 | 0 | 0 | 0 | 0 | 0 |

Niet herleidbaar (242):

- [results] **50**: We study ResNet-18 models on CIFAR-10 and CIFAR-100 under controlled subsampling (50, 100, and 500 images/class for CIFAR-10; 25 and 100 images/class for CIFAR-100), with five random seeds per conditi
- [results] **100**: We study ResNet-18 models on CIFAR-10 and CIFAR-100 under controlled subsampling (50, 100, and 500 images/class for CIFAR-10; 25 and 100 images/class for CIFAR-100), with five random seeds per conditi
- [results] **500**: We study ResNet-18 models on CIFAR-10 and CIFAR-100 under controlled subsampling (50, 100, and 500 images/class for CIFAR-10; 25 and 100 images/class for CIFAR-100), with five random seeds per conditi
- [results] **25**: We study ResNet-18 models on CIFAR-10 and CIFAR-100 under controlled subsampling (50, 100, and 500 images/class for CIFAR-10; 25 and 100 images/class for CIFAR-100), with five random seeds per conditi
- [results] **100**: We study ResNet-18 models on CIFAR-10 and CIFAR-100 under controlled subsampling (50, 100, and 500 images/class for CIFAR-10; 25 and 100 images/class for CIFAR-100), with five random seeds per conditi
- [results] **50**: Results show that baseline models are highly vulnerable in the smallest regimes (CIFAR-10, 50/class: attack AUC = 0.861 ± 0.012).
- [results] **0.861** (resultaat): Results show that baseline models are highly vulnerable in the smallest regimes (CIFAR-10, 50/class: attack AUC = 0.861 ± 0.012).
- [results] **0.012** (resultaat): Results show that baseline models are highly vulnerable in the smallest regimes (CIFAR-10, 50/class: attack AUC = 0.861 ± 0.012).
- [results] **0.802** (resultaat): Weight decay alone reduces leakage moderately (AUC to 0.802 ± 0.010), label smoothing alone improves both utility and privacy further (AUC 0.764 ± 0.011), and their combination performs best (AUC 0.70
- [results] **0.010** (resultaat): Weight decay alone reduces leakage moderately (AUC to 0.802 ± 0.010), label smoothing alone improves both utility and privacy further (AUC 0.764 ± 0.011), and their combination performs best (AUC 0.70
- [results] **0.764** (resultaat): Weight decay alone reduces leakage moderately (AUC to 0.802 ± 0.010), label smoothing alone improves both utility and privacy further (AUC 0.764 ± 0.011), and their combination performs best (AUC 0.70
- [results] **0.011** (resultaat): Weight decay alone reduces leakage moderately (AUC to 0.802 ± 0.010), label smoothing alone improves both utility and privacy further (AUC 0.764 ± 0.011), and their combination performs best (AUC 0.70
- [results] **0.701** (resultaat): Weight decay alone reduces leakage moderately (AUC to 0.802 ± 0.010), label smoothing alone improves both utility and privacy further (AUC 0.764 ± 0.011), and their combination performs best (AUC 0.70
- [results] **0.013** (resultaat): Weight decay alone reduces leakage moderately (AUC to 0.802 ± 0.010), label smoothing alone improves both utility and privacy further (AUC 0.764 ± 0.011), and their combination performs best (AUC 0.70
- [results] **6.9** (resultaat): Weight decay alone reduces leakage moderately (AUC to 0.802 ± 0.010), label smoothing alone improves both utility and privacy further (AUC 0.764 ± 0.011), and their combination performs best (AUC 0.70
- [results] **0.82** (resultaat): Across all settings, attack AUC correlates strongly with generalization gap (Pearson \(r = 0.82, p < 0.001\)).
- [results] **0.001** (resultaat): Across all settings, attack AUC correlates strongly with generalization gap (Pearson \(r = 0.82, p < 0.001\)).
- [results] **0.01** (resultaat): A two-way ANOVA confirms significant main effects of both weight decay and label smoothing on attack AUC (\(p < 0.01\)) and a significant interaction (\(p = 0.02\)), indicating complementary privacy b
- [results] **0.02** (resultaat): A two-way ANOVA confirms significant main effects of both weight decay and label smoothing on attack AUC (\(p < 0.01\)) and a significant interaction (\(p = 0.02\)), indicating complementary privacy b
- [results] **4**: 4.
- [results] **5**: - Weight decay \(\lambda \in \{0, 5\times10^{-4}\}\) (main comparison)
- [results] **4**: - Weight decay \(\lambda \in \{0, 5\times10^{-4}\}\) (main comparison)
- [results] **0.1** (resultaat): - Label smoothing \(\alpha \in \{0, 0.1\}\)
- [results] **50**: - **CIFAR-10**: regimes of 50, 100, 500 images/class.
- [results] **100**: - **CIFAR-10**: regimes of 50, 100, 500 images/class.
- [results] **500**: - **CIFAR-10**: regimes of 50, 100, 500 images/class.
- [results] **25**: - **CIFAR-100**: regimes of 25, 100 images/class.
- [results] **100**: - **CIFAR-100**: regimes of 25, 100 images/class.
- [results] **0.9** (resultaat): - Optimizer: SGD + momentum 0.9
- [results] **200**: - Epochs: 200
- [results] **0.1** (resultaat): - Initial LR: 0.1 with cosine decay
- [results] **128**: - Batch size: 128
- [results] **5**: - Seeds: 5 per condition
- [results] **5**: CIFAR-10 utility (mean ± std across 5 seeds)
- [results] **50**: | 50/class | (0, 0) | 100.0 ± 0.0 | 62.4 ± 0.8 | 37.6 |
- [results] **100.0** (resultaat): | 50/class | (0, 0) | 100.0 ± 0.0 | 62.4 ± 0.8 | 37.6 |
- [results] **0.0** (resultaat): | 50/class | (0, 0) | 100.0 ± 0.0 | 62.4 ± 0.8 | 37.6 |
- [results] **62.4** (resultaat): | 50/class | (0, 0) | 100.0 ± 0.0 | 62.4 ± 0.8 | 37.6 |
- [results] **0.8** (resultaat): | 50/class | (0, 0) | 100.0 ± 0.0 | 62.4 ± 0.8 | 37.6 |
- [results] **37.6** (resultaat): | 50/class | (0, 0) | 100.0 ± 0.0 | 62.4 ± 0.8 | 37.6 |
- [results] **50**: | 50/class | (5e-4, 0) | 98.3 ± 0.4 | 65.8 ± 0.7 | 32.5 |
- [results] **98.3** (resultaat): | 50/class | (5e-4, 0) | 98.3 ± 0.4 | 65.8 ± 0.7 | 32.5 |
- [results] **0.4** (resultaat): | 50/class | (5e-4, 0) | 98.3 ± 0.4 | 65.8 ± 0.7 | 32.5 |
- [results] **65.8** (resultaat): | 50/class | (5e-4, 0) | 98.3 ± 0.4 | 65.8 ± 0.7 | 32.5 |
- [results] **0.7** (resultaat): | 50/class | (5e-4, 0) | 98.3 ± 0.4 | 65.8 ± 0.7 | 32.5 |
- [results] **32.5** (resultaat): | 50/class | (5e-4, 0) | 98.3 ± 0.4 | 65.8 ± 0.7 | 32.5 |
- [results] **50**: | 50/class | (0, 0.1) | 96.9 ± 0.5 | 67.1 ± 0.6 | 29.8 |
- [results] **0.1** (resultaat): | 50/class | (0, 0.1) | 96.9 ± 0.5 | 67.1 ± 0.6 | 29.8 |
- [results] **96.9** (resultaat): | 50/class | (0, 0.1) | 96.9 ± 0.5 | 67.1 ± 0.6 | 29.8 |
- [results] **0.5** (resultaat): | 50/class | (0, 0.1) | 96.9 ± 0.5 | 67.1 ± 0.6 | 29.8 |
- [results] **67.1** (resultaat): | 50/class | (0, 0.1) | 96.9 ± 0.5 | 67.1 ± 0.6 | 29.8 |
- [results] **0.6** (resultaat): | 50/class | (0, 0.1) | 96.9 ± 0.5 | 67.1 ± 0.6 | 29.8 |
- [results] **29.8** (resultaat): | 50/class | (0, 0.1) | 96.9 ± 0.5 | 67.1 ± 0.6 | 29.8 |
- [results] **50**: | 50/class | (5e-4, 0.1) | 94.8 ± 0.7 | **69.3 ± 0.6** | **25.5** |
- [results] **0.1** (resultaat): | 50/class | (5e-4, 0.1) | 94.8 ± 0.7 | **69.3 ± 0.6** | **25.5** |
- [results] **94.8** (resultaat): | 50/class | (5e-4, 0.1) | 94.8 ± 0.7 | **69.3 ± 0.6** | **25.5** |
- [results] **0.7** (resultaat): | 50/class | (5e-4, 0.1) | 94.8 ± 0.7 | **69.3 ± 0.6** | **25.5** |
- [results] **69.3** (resultaat): | 50/class | (5e-4, 0.1) | 94.8 ± 0.7 | **69.3 ± 0.6** | **25.5** |
- [results] **0.6** (resultaat): | 50/class | (5e-4, 0.1) | 94.8 ± 0.7 | **69.3 ± 0.6** | **25.5** |
- [results] **25.5** (resultaat): | 50/class | (5e-4, 0.1) | 94.8 ± 0.7 | **69.3 ± 0.6** | **25.5** |

## Referenties

12 referenties: {'verified': 11, 'metadata_mismatch': 1}.
Niet-papers (figuur, dataset, ...): 0.
Citaten in de tekst: 12, zonder referentie: 0.

- metadata_mismatch: Loshchilov (2019) Decoupled Weight Decay Regularization
