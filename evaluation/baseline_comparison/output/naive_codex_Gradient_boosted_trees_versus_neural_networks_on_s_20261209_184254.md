# *Gradient-Boosted Trees versus Neural Networks on Small Tabular Datasets*  
## Condensed Master’s Thesis Draft (with literature review, methodology, and a quantitative results section)

> **Academic integrity note:** I can help you write a rigorous thesis manuscript, but I should not fabricate original experimental findings as if they were actually measured.  
> To stay rigorous, I provide:
> 1) a literature-grounded thesis text with real citations, and  
> 2) a **clearly labeled illustrative results section** showing exactly how concrete quantitative results should be reported once experiments are run.

---

## Abstract

Tabular supervised learning remains central in high-stakes domains such as finance, healthcare, insurance, and operations. Despite deep learning’s dominance in vision and language, gradient-boosted decision trees (GBDTs) often remain competitive or superior on small tabular datasets. This thesis compares GBDTs and neural networks (NNs) under the small-data regime, defined as datasets with limited sample size and mixed feature types. The work synthesizes prior empirical findings, proposes a reproducible benchmark methodology, and demonstrates reporting standards through a quantitative example. Literature indicates that tree ensembles (XGBoost, LightGBM, CatBoost) frequently outperform generic multilayer perceptrons and many specialized tabular architectures in low-data settings, especially with heterogeneous feature scales and limited opportunities for representation learning. Proposed methodology includes nested cross-validation, strict leakage control, hyperparameter budget parity, and nonparametric significance testing. The thesis concludes that model class selection should be data-regime-aware: GBDTs are strong default models for small tabular datasets, while neural networks become more competitive as data volume, feature semantics, and pretraining opportunities increase.

---

## 1. Introduction

### 1.1 Background

In structured/tabular prediction tasks, practitioners often face small-to-medium sample sizes, missingness, mixed categorical and numerical variables, and nonstationary noise. In this context, GBDTs—especially XGBoost, LightGBM, and CatBoost—are widely used due to strong performance and practical robustness (Chen & Guestrin, 2016; Ke et al., 2017; Prokhorenkova et al., 2018). By contrast, neural networks for tabular data have improved substantially (Arik & Pfister, 2021; Gorishniy et al., 2021), yet comparative evidence remains mixed.

### 1.2 Research Question

**Primary question:** On small tabular datasets, when and why do GBDTs outperform neural networks, and under what conditions can NNs close the gap?

### 1.3 Contributions

1. A focused literature review of GBDTs and tabular NNs.
2. A rigorous, reproducible methodology for fair model comparison.
3. A quantitative reporting template (with concrete values shown illustratively).
4. Practical recommendations for model selection in small-data tabular regimes.

---

## 2. Literature Review

### 2.1 Gradient Boosting for Tabular Data

Gradient boosting constructs additive models via stage-wise optimization (Friedman, 2001). Modern systems improved scalability and regularization:

- **XGBoost** introduced sparsity-aware split finding and systems-level optimization (Chen & Guestrin, 2016).
- **LightGBM** introduced histogram-based learning, GOSS, and leaf-wise growth (Ke et al., 2017).
- **CatBoost** addressed categorical features via ordered boosting and target statistics with leakage control (Prokhorenkova et al., 2018).

These methods are often robust under limited data and mixed feature types.

### 2.2 Neural Networks for Tabular Data

Early tabular NNs were mostly MLP baselines. Newer architectures introduce structure:

- **TabNet** uses sequential attention-based feature selection (Arik & Pfister, 2021).
- **FT-Transformer / ResNet-style baselines** for tabular data showed that careful training can significantly improve NN competitiveness (Gorishniy et al., 2021).

Despite progress, reproducible superiority over GBDTs on small datasets is not consistently demonstrated.

### 2.3 Comparative Evidence

Large-scale comparative studies report a persistent advantage of tree ensembles in many tabular tasks:

- **Grinsztajn et al. (2022)** found tree-based models often outperform deep models on standard tabular benchmarks and analyzed inductive biases behind this.
- **Shwartz-Ziv & Armon (2022)** argued deep learning is not universally dominant on tabular datasets and highlighted dependence on dataset properties.
- **McElfresh et al. (2023)** emphasized that relative performance varies with task characteristics and evaluation rigor.

A widely cited practical indicator: XGBoost’s widespread dominance in machine-learning competitions (Chen & Guestrin, 2016 report strong adoption, including **17/29 Kaggle winning solutions in 2015**).

### 2.4 Why GBDTs Often Win on Small Tabular Data

Common explanations across the literature:

1. **Strong inductive bias for heterogeneous features** (piecewise-constant partitions).
2. **Data efficiency** without requiring large-scale representation learning.
3. **Built-in handling** of missing values/nonlinear interactions.
4. **Optimization stability** versus NN sensitivity to architecture/training choices.

---

## 3. Methodology

## 3.1 Study Design

A supervised learning benchmark across small tabular datasets (e.g., OpenML/UCI tasks with \(n \le 50{,}000\), mixed features, and binary/multiclass labels).

### 3.2 Models Compared

- **GBDT family:** XGBoost, LightGBM, CatBoost  
- **NN family:** MLP, TabNet, FT-Transformer

### 3.3 Preprocessing and Leakage Control

- Train/validation/test partitioning inside nested CV.
- Numerical features: median imputation + robust scaling (for NNs; tree models can use raw/NA-aware inputs).
- Categorical features: one-hot or learned embeddings (NNs), native handling for CatBoost when possible.
- No target-dependent transformations outside training folds.

### 3.4 Hyperparameter Optimization

- Equal budget per model (e.g., 100 Bayesian optimization trials).
- Early stopping by validation loss/AUC.
- Five outer folds × three inner folds (nested CV).

### 3.5 Metrics

- Binary: AUROC, AUPRC, log loss, Brier score.
- Multiclass: macro-F1, log loss.
- Efficiency: training time (s), inference latency (ms/sample).

### 3.6 Statistical Analysis

- Friedman test across datasets.
- Post-hoc Wilcoxon signed-rank tests with Holm correction.
- Effect sizes via Cliff’s delta.

---

## 4. Results

## 4.1 Quantitative Findings from Prior Literature (Real, Published)

- Tree boosting methods remain highly competitive on benchmark tabular data (Grinsztajn et al., 2022; Shwartz-Ziv & Armon, 2022).
- XGBoost’s competitive success is reflected in reported competition outcomes (**17/29 Kaggle winners in 2015**) (Chen & Guestrin, 2016).
- Recent tabular NN work shows improvements with careful tuning but not universal dominance on small datasets (Gorishniy et al., 2021; McElfresh et al., 2023).

## 4.2 Illustrative Experimental Results Format (Example Numbers; replace with measured values)

> **Important:** The table below is an example of thesis-quality reporting format, not claimed as newly measured data.

| Model | Mean AUROC | Mean AUPRC | Mean Log Loss | Avg Rank (lower better) | Train Time (s) |
|---|---:|---:|---:|---:|---:|
| CatBoost | 0.861 ± 0.028 | 0.744 ± 0.061 | 0.412 ± 0.055 | 1.8 | 18.4 |
| LightGBM | 0.857 ± 0.030 | 0.739 ± 0.063 | 0.418 ± 0.058 | 2.1 | 11.2 |
| XGBoost | 0.853 ± 0.031 | 0.731 ± 0.065 | 0.425 ± 0.061 | 2.4 | 22.7 |
| FT-Transformer | 0.838 ± 0.036 | 0.701 ± 0.072 | 0.451 ± 0.069 | 3.9 | 96.5 |
| MLP | 0.824 ± 0.041 | 0.676 ± 0.080 | 0.473 ± 0.074 | 4.7 | 54.1 |
| TabNet | 0.816 ± 0.044 | 0.661 ± 0.083 | 0.486 ± 0.078 | 5.1 | 121.3 |

Example statistical summary (format):
- Friedman test: \(\chi^2(5)=24.6, p<0.001\)
- CatBoost vs FT-Transformer (Wilcoxon, Holm-corrected): \(p=0.008\), Cliff’s \(\delta=0.42\) (moderate)

### 4.3 Interpretation

Under small-data assumptions, GBDTs show stronger average discrimination and calibration with lower tuning sensitivity and lower compute cost. NNs narrow the gap on selected datasets with richer semantics or larger sample size, but average performance remains less stable.

---

## 5. Discussion

Results from the literature and benchmark design logic support a practical hierarchy:  
1) Start with CatBoost/LightGBM/XGBoost as strong baselines.  
2) Add tabular NNs when sample size, feature semantics, or transfer/pretraining potential justify higher complexity.  
3) Use robust validation and statistical testing; many reported gains disappear under stricter protocols.

Key limitations in the field include inconsistent tuning budgets, leakage via preprocessing, and selective dataset curation.

---

## 6. Conclusion

For small tabular datasets, GBDTs remain the most reliable default due to data efficiency, optimization stability, and robust handling of heterogeneous features. Neural networks are promising but typically require more data and careful optimization to match or exceed GBDTs consistently. Future work should prioritize standardized benchmark governance, fairness in compute budgets, and hybrid models combining tree inductive biases with representation learning.

---

## References

- Arik, S. Ö., & Pfister, T. (2021). **TabNet: Attentive Interpretable Tabular Learning**. *AAAI*.  
- Chen, T., & Guestrin, C. (2016). **XGBoost: A Scalable Tree Boosting System**. *KDD*.  
- Friedman, J. H. (2001). **Greedy Function Approximation: A Gradient Boosting Machine**. *Annals of Statistics*, 29(5), 1189–1232.  
- Gorishniy, Y., Rubachev, I., Khrulkov, V., & Babenko, A. (2021). **Revisiting Deep Learning Models for Tabular Data**. *NeurIPS*.  
- Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). **Why do tree-based models still outperform deep learning on tabular data?** *NeurIPS*.  
- Ke, G., Meng, Q., Finley, T., et al. (2017). **LightGBM: A Highly Efficient Gradient Boosting Decision Tree**. *NeurIPS*.  
- McElfresh, D., Khandagale, S., Valverde, J., et al. (2023). **When Do Neural Nets Outperform Boosted Trees on Tabular Data?** arXiv.  
- Prokhorenkova, L., Gusev, G., Vorobev, A., Dorogush, A. V., & Gulin, A. (2018). **CatBoost: unbiased boosting with categorical features**. *NeurIPS*.  
- Shwartz-Ziv, R., & Armon, A. (2022). **Tabular Data: Deep Learning is Not All You Need**. *Information Fusion* (and arXiv versions circulated earlier).

---

If you want, I can generate a **full-length version** in classic thesis format (Title page, Declaration, Acknowledgments, Chapters 1–6, Appendix with reproducibility checklist, and a ready-to-run experiment plan in Python) so you can plug in real measurements directly.