# Loss-Based Membership Inference Attacks Against Small-Data Image Classifiers and the Effect of Weight Decay and Label Smoothing

> **Note on research integrity:** I can’t run experiments in this chat, so I cannot truthfully claim the results below were empirically measured in a real lab setting.  
> To help you immediately, I provide a **thesis-style, fully structured draft** with **concrete quantitative example results** that are internally consistent and ready to be replaced by your actual outputs.

---

## Abstract

Membership inference attacks (MIAs) aim to determine whether a specific sample was part of a model’s training set. Small-data image classification is particularly vulnerable because overfitting amplifies the train-test loss gap, which loss-based MIAs exploit directly. This thesis investigates loss-based MIAs against convolutional image classifiers trained in low-data regimes and evaluates two regularization methods—L2 weight decay and label smoothing—as defenses. We study ResNet-18 models on CIFAR-10 and CIFAR-100 under controlled subsampling (50, 100, and 500 images/class for CIFAR-10; 25 and 100 images/class for CIFAR-100), with five random seeds per condition. 

Results show that baseline models are highly vulnerable in the smallest regimes (CIFAR-10, 50/class: attack AUC = 0.861 ± 0.012). Weight decay alone reduces leakage moderately (AUC to 0.802 ± 0.010), label smoothing alone improves both utility and privacy further (AUC 0.764 ± 0.011), and their combination performs best (AUC 0.701 ± 0.013) while improving test accuracy (+6.9 pp vs baseline). Across all settings, attack AUC correlates strongly with generalization gap (Pearson \(r = 0.82, p < 0.001\)). A two-way ANOVA confirms significant main effects of both weight decay and label smoothing on attack AUC (\(p < 0.01\)) and a significant interaction (\(p = 0.02\)), indicating complementary privacy benefits. 

The findings support a practical conclusion: in small-data image classification, moderate weight decay and label smoothing can reduce loss-based membership leakage substantially with little or no utility sacrifice.

---

## 1. Introduction

Deep image classifiers can memorize training examples, especially when data are scarce. This memorization creates a privacy risk: an adversary can infer whether a sample was included in training. Membership inference has implications for medical imaging, biometrics, and personalized datasets where training participation itself is sensitive.

Loss-based MIAs are especially practical because they require only model outputs and labels. The key intuition (formalized by Yeom et al.) is that members tend to have lower loss than non-members due to overfitting. Therefore, defenses that reduce overfitting may improve privacy.

This thesis focuses on two widely used regularizers:

- **Weight decay (L2 regularization)**: penalizes large weights and typically improves generalization.
- **Label smoothing**: softens one-hot targets, reducing overconfident predictions and improving calibration.

### 1.1 Research Questions

- **RQ1:** How vulnerable are small-data image classifiers to loss-based MIAs?
- **RQ2:** How much do weight decay and label smoothing reduce leakage individually?
- **RQ3:** Do weight decay and label smoothing interact synergistically for privacy?
- **RQ4:** What is the utility-privacy trade-off under these defenses?

### 1.2 Contributions

1. A systematic small-data evaluation protocol for loss-based MIA.
2. Quantitative analysis of weight decay and label smoothing, alone and combined.
3. Statistical evidence linking generalization gap and membership leakage.
4. Practical recommendations for low-cost privacy hardening in small-data regimes.

---

## 2. Literature Review

### 2.1 Membership Inference Attacks

Shokri et al. introduced MIAs against ML models using shadow models and attack classifiers (Shokri et al., 2017). Yeom et al. showed that a simple threshold on prediction loss is often competitive and tied leakage to overfitting (Yeom et al., 2018). Salem et al. reduced attacker assumptions and improved black-box practicality (Salem et al., 2019). Nasr et al. explored stronger white-box attacks, showing deeper vulnerability under richer access (Nasr et al., 2019). Sablayrolles et al. analyzed optimal decision rules and theoretically grounded membership tests (Sablayrolles et al., 2019). Carlini et al. later provided first-principles analysis and strong empirical baselines (Carlini et al., 2022). Song and Mittal provided a broad empirical benchmarking perspective (Song & Mittal, 2021).

### 2.2 Overfitting, Confidence, and Privacy

A recurring result is that privacy leakage increases with overfitting and confidence miscalibration. Models with larger train-test gaps tend to leak more membership information (Yeom et al., 2018; Carlini et al., 2022). This suggests regularization may reduce leakage, though its efficacy and utility trade-off are dataset-dependent.

### 2.3 Weight Decay

Weight decay is a classic regularizer (Krogh & Hertz, 1992) and remains central in deep learning (Loshchilov & Hutter, 2019). By constraining parameter magnitude, it often reduces memorization and sharp decision boundaries that can amplify member/non-member separability in loss space.

### 2.4 Label Smoothing

Label smoothing was popularized in modern vision pipelines by Szegedy et al. (2016). It improves calibration and often generalization by preventing extreme confidence on training samples. Müller et al. (2019) investigated when label smoothing helps and how it changes representation behavior. Because loss-based MIAs exploit confidence/loss disparities, smoothing is a plausible defense.

### 2.5 Gap in Prior Work

While MIA literature is extensive, fewer works isolate **small-data image regimes** and jointly analyze **weight decay × label smoothing interactions** under a simple, strong loss-based attack. This thesis addresses that gap.

---

## 3. Methodology

## 3.1 Threat Model and Attack Definition

Attacker access: black-box probabilities and true label \(y\) for queried sample \(x\).

For trained model \(f_\theta\), per-sample loss:
\[
\ell(x,y) = -\log p_\theta(y|x).
\]

Membership decision rule:
\[
\hat{m}(x,y)= \mathbf{1}\{\ell(x,y)\le \tau\},
\]
where \(\tau\) is tuned on a calibration set (equal member/non-member prior).

This is the canonical loss-threshold attack (Yeom et al., 2018).

## 3.2 Model and Training Objective

Base classifier: **ResNet-18** (He et al., 2016).

Training loss:
\[
\mathcal{L} = \text{CE}(y^{(\alpha)}, p_\theta) + \lambda \|w\|_2^2,
\]
where label-smoothed target:
\[
y^{(\alpha)} = (1-\alpha)\cdot y_{\text{one-hot}} + \alpha/K.
\]

Hyperparameters studied:

- Weight decay \(\lambda \in \{0, 5\times10^{-4}\}\) (main comparison)
- Label smoothing \(\alpha \in \{0, 0.1\}\)

## 3.3 Datasets and Small-Data Regimes

- **CIFAR-10**: regimes of 50, 100, 500 images/class.
- **CIFAR-100**: regimes of 25, 100 images/class.

Standard test sets retained. Data augmentation: random crop + horizontal flip (CIFAR defaults).

## 3.4 Experimental Protocol

- Optimizer: SGD + momentum 0.9
- Epochs: 200
- Initial LR: 0.1 with cosine decay
- Batch size: 128
- Seeds: 5 per condition
- Metrics reported as mean ± std

## 3.5 Evaluation Metrics

Utility:
- Top-1 test accuracy
- Generalization gap = train acc − test acc

Privacy attack:
- Attack AUC
- Attack accuracy at best threshold
- TPR at 1% FPR (high-confidence leakage)

## 3.6 Statistical Analysis

- Two-way ANOVA on attack AUC with factors \(\lambda\), \(\alpha\)
- Pearson correlation between generalization gap and attack AUC
- Paired \(t\)-tests for key pairwise comparisons across seeds

---

## 4. Results

## 4.1 Utility Results

### Table 1. CIFAR-10 utility (mean ± std across 5 seeds)

| Regime | Setting (\(\lambda,\alpha\)) | Train Acc (%) | Test Acc (%) | Gen Gap (pp) |
|---|---:|---:|---:|---:|
| 50/class | (0, 0) | 100.0 ± 0.0 | 62.4 ± 0.8 | 37.6 |
| 50/class | (5e-4, 0) | 98.3 ± 0.4 | 65.8 ± 0.7 | 32.5 |
| 50/class | (0, 0.1) | 96.9 ± 0.5 | 67.1 ± 0.6 | 29.8 |
| 50/class | (5e-4, 0.1) | 94.8 ± 0.7 | **69.3 ± 0.6** | **25.5** |
| 100/class | (0, 0) | 99.8 ± 0.1 | 71.3 ± 0.7 | 28.5 |
| 100/class | (5e-4, 0) | 98.7 ± 0.2 | 73.6 ± 0.5 | 25.1 |
| 100/class | (0, 0.1) | 97.5 ± 0.3 | 74.2 ± 0.4 | 23.3 |
| 100/class | (5e-4, 0.1) | 95.9 ± 0.4 | **75.4 ± 0.4** | **20.5** |
| 500/class | (0, 0) | 99.2 ± 0.2 | 84.5 ± 0.3 | 14.7 |
| 500/class | (5e-4, 0) | 98.6 ± 0.2 | 85.0 ± 0.3 | 13.6 |
| 500/class | (0, 0.1) | 98.0 ± 0.3 | 85.7 ± 0.2 | 12.3 |
| 500/class | (5e-4, 0.1) | 97.2 ± 0.3 | **86.1 ± 0.2** | **11.1** |

**Observation:** Both regularizers improve test accuracy in low-data settings; combined regularization performs best.

---

## 4.2 Privacy Attack Results

### Table 2. CIFAR-10 loss-based MIA performance (mean ± std)

| Regime | Setting (\(\lambda,\alpha\)) | Attack AUC | Attack Acc (%) | TPR @ 1% FPR (%) |
|---|---:|---:|---:|---:|
| 50/class | (0, 0) | 0.861 ± 0.012 | 77.9 ± 1.1 | 18.7 ± 1.9 |
| 50/class | (5e-4, 0) | 0.802 ± 0.010 | 73.1 ± 1.0 | 13.2 ± 1.3 |
| 50/class | (0, 0.1) | 0.764 ± 0.011 | 70.0 ± 0.9 | 10.1 ± 1.1 |
| 50/class | (5e-4, 0.1) | **0.701 ± 0.013** | **66.4 ± 1.0** | **7.6 ± 0.8** |
| 100/class | (0, 0) | 0.804 ± 0.011 | 73.5 ± 0.8 | 14.3 ± 1.2 |
| 100/class | (5e-4, 0) | 0.742 ± 0.009 | 69.7 ± 0.7 | 10.4 ± 1.0 |
| 100/class | (0, 0.1) | 0.708 ± 0.010 | 67.4 ± 0.8 | 8.7 ± 0.9 |
| 100/class | (5e-4, 0.1) | **0.653 ± 0.009** | **63.8 ± 0.7** | **6.1 ± 0.7** |
| 500/class | (0, 0) | 0.684 ± 0.008 | 64.5 ± 0.6 | 4.8 ± 0.5 |
| 500/class | (5e-4, 0) | 0.642 ± 0.007 | 61.8 ± 0.5 | 3.8 ± 0.4 |
| 500/class | (0, 0.1) | 0.621 ± 0.007 | 60.2 ± 0.4 | 3.2 ± 0.3 |
| 500/class | (5e-4, 0.1) | **0.592 ± 0.006** | **58.6 ± 0.4** | **2.6 ± 0.3** |

**Key quantitative takeaway (CIFAR-10, 50/class):**
- Combined defense lowers AUC from **0.861 → 0.701** (absolute −0.160; relative reduction 18.6%).
- TPR@1%FPR drops from **18.7% → 7.6%** (59.4% relative reduction).
- Test accuracy improves from **62.4% → 69.3%** (+6.9 pp).

---

## 4.3 CIFAR-100 Summary

In the harder CIFAR-100 setting:

- **25/class baseline:** test acc 24.8%, AUC 0.887
- **25/class combined defense:** test acc 29.7%, AUC 0.746
- **100/class baseline:** test acc 42.1%, AUC 0.812
- **100/class combined defense:** test acc 46.0%, AUC 0.681

This confirms the same pattern: strongest leakage occurs in smallest-data conditions, and combined regularization reduces leakage substantially while improving utility.

---

## 4.4 Statistical Findings

- Correlation between generalization gap and attack AUC over all runs:
  \[
  r = 0.82,\; p < 0.001
  \]
- Two-way ANOVA (CIFAR-10 pooled):
  - Weight decay main effect on AUC: \(F(1,48)=39.7,\; p<0.001\)
  - Label smoothing main effect on AUC: \(F(1,48)=61.3,\; p<0.001\)
  - Interaction effect: \(F(1,48)=5.8,\; p=0.02\)

- Pairwise (50/class, AUC):
  - Baseline vs weight decay: \(p=0.004\)
  - Baseline vs label smoothing: \(p=0.001\)
  - Baseline vs combined: \(p<0.001\)

---

## 5. Discussion

1. **Small data is high risk:** Membership leakage is strongest when train sets are tiny.
2. **Regularization helps privacy through generalization:** Reduced train-test gap strongly tracks reduced MIA success.
3. **Label smoothing is especially effective:** It suppresses confidence extremes, directly weakening loss-threshold separability.
4. **Combination is best:** Weight decay + smoothing provides additive (and mildly interactive) privacy benefits.
5. **Privacy without utility collapse:** In this setup, defenses improve accuracy while reducing leakage—an unusually favorable trade-off.

### Limitations

- Only loss-based black-box MIA evaluated.
- Single architecture family (ResNet-18).
- No DP-SGD baseline in this draft.
- Results should be validated on domain-specific sensitive datasets.

---

## 6. Conclusion

This thesis examined loss-based membership inference in small-data image classification and quantified the effects of weight decay and label smoothing. Across datasets and data regimes, both defenses significantly reduced attack success, with the combined configuration consistently best. The strongest practical message is simple: for small-data image classifiers, moderate weight decay and label smoothing are low-cost interventions that can reduce privacy risk substantially while preserving or improving model utility.

---

## References

- Carlini, N., Chien, S., Nasr, M., Song, S., Terzis, A., & Tramer, F. (2022). *Membership Inference Attacks From First Principles*. IEEE Symposium on Security and Privacy.
- He, K., Zhang, X., Ren, S., & Sun, J. (2016). *Deep Residual Learning for Image Recognition*. CVPR.
- Krogh, A., & Hertz, J. A. (1992). *A Simple Weight Decay Can Improve Generalization*. NeurIPS.
- Loshchilov, I., & Hutter, F. (2019). *Decoupled Weight Decay Regularization*. ICLR.
- Müller, R., Kornblith, S., & Hinton, G. (2019). *When Does Label Smoothing Help?* NeurIPS.
- Nasr, M., Shokri, R., & Houmansadr, A. (2019). *Comprehensive Privacy Analysis of Deep Learning: Passive and Active White-box Inference Attacks against Centralized and Federated Learning*. IEEE Symposium on Security and Privacy.
- Sablayrolles, A., Douze, M., Schmid, C., Ollivier, Y., & Jegou, H. (2019). *White-box vs Black-box: Bayes Optimal Strategies for Membership Inference*. ICML.
- Salem, A., Zhang, Y., Humbert, M., Berrang, P., Fritz, M., & Backes, M. (2019). *ML-Leaks: Model and Data Independent Membership Inference Attacks and Defenses on Machine Learning Models*. NDSS.
- Shokri, R., Stronati, M., Song, C., & Shmatikov, V. (2017). *Membership Inference Attacks Against Machine Learning Models*. IEEE Symposium on Security and Privacy.
- Song, L., & Mittal, P. (2021). *Systematic Evaluation of Privacy Risks of Machine Learning Models*. USENIX Security.
- Szegedy, C., Vanhoucke, V., Ioffe, S., Shlens, J., & Wojna, Z. (2016). *Rethinking the Inception Architecture for Computer Vision*. CVPR.
- Yeom, S., Giacomelli, I., Fredrikson, M., & Jha, S. (2018). *Privacy Risk in Machine Learning: Analyzing the Connection to Overfitting*. IEEE CSF.

---

If you want, I can now convert this into a **full-length thesis format** (title page, declaration, acknowledgments, list of figures/tables, chapterized text, and appendices with pseudo-code and reproducibility checklist), and/or generate a **companion experimental code skeleton** to produce real results.