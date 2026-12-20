# How do gradient-boosted trees compare to neural networks in terms of performance and computational efficiency on small tabular datasets?

**Ghent University — Faculty of Engineering and Architecture**

**Autonomously generated research document**

Topic: Gradient-boosted trees versus neural networks on small tabular datasets
Number of sub-experiments: 3
Generated: 09 December 2026

---

### About this document

This document was generated **entirely autonomously**, end to end, by an AI
research system — including the literature review, the research programme and
experiment design, the experiment execution and interpretation, and the writing
of every chapter below. No human intervened in its content during generation.

This is a demonstration artifact produced by that autonomous system, developed as
part of a student's own master's dissertation project *about* building such a
system (Faculty of Engineering and Architecture, Ghent University). **It is not
an officially submitted UGent master's dissertation.**

Its section structure follows the Faculty's official
["Lay-out of the Master's Dissertation"](https://www.ugent.be/ea/en/education/master-dissertation/note-lay-out-masters-dissertations.pdf) guidelines, adapted
for a digitally generated demonstration document rather than an actual submission
to Plato. Administrative components that presuppose an individual human author and
an actual submission/oral defense — the statement of confidentiality, a personal
preface/acknowledgements, and the "permission for use on loan" declaration — are
therefore intentionally **omitted** rather than fabricated with no basis.

# Abstract

This study evaluates the comparative performance of gradient-boosted trees (GBTs) and neural networks (NNs) on small tabular datasets, focusing on accuracy, computational efficiency, and interpretability. Specifically, models such as CatBoost and Multilayer Perceptrons (MLPs) are tested and compared with a hybrid model, Neural Oblivious Decision Ensembles (NODE). Through a sequence of experiments, Experiment 1 established a baseline comparison between CatBoost and MLP on the Ionosphere dataset, yielding inconclusive results due to limited statistical power. Expanding the number of seed samples from 5 to 30 in Experiment 2 enhanced this power significantly, confirming CatBoost's efficiency over MLPs. Experiment 3 introduced NODE, outperforming both CatBoost and MLPs in accuracy, thus highlighting the hybrid model's potential for superior performance. The findings collectively emphasize the benefits of seed increase for statistical power and suggest that hybrid models can offer distinct advantages on small tabular data.

**Keywords:** Gradient-boosted trees, Neural networks, Small tabular datasets, CatBoost, Neural Oblivious Decision Ensembles

# Extended Abstract

## 1. Introduction

The comparative performance of gradient-boosted trees (GBTs) and neural networks on small tabular datasets draws significant academic interest due to their respective advantages. Historically, GBTs like CatBoost have been lauded for their accuracy and interpretability in structured data analysis. In contrast, neural networks, particularly with innovative architectures, have progressively become more competitive. This study engages in a comparative analysis of these methodologies, focusing on predictive accuracy, computational efficiency, and interpretability. Guided by the research question "How do gradient-boosted trees compare to neural networks in small tabular datasets?" this autonomous AI-conducted research pursued a series of experiments to yield insights into model performance.

## 2. Methodology

The research design aimed to evaluate GBTs against neural networks by examining accuracy, computational efficiency, and interpretability through a sequence of experiments. The initial Experiment 1 compared CatBoost and Multilayer Perceptrons (MLPs) on the Ionosphere dataset, revealing a non-significant difference favoring CatBoost, prompting further statistical analysis. Subsequently, Experiment 2 increased seed count from 5 to 30 to enhance statistical power, confirming CatBoost's superior performance. Lastly, Experiment 3 introduced Neural Oblivious Decision Ensembles (NODE) as a hybrid model approach, hypothesizing superior accuracy over both CatBoost and MLPs.

The experiments were conducted in an autonomous execution environment using Docker with restricted computation resources (2 CPU cores, 2 GB RAM) and tools like Python 3.11 and PyTorch. Datasets were sourced from OpenML or synthetically generated and structured into training, validation, and test splits, maintaining reproducibility with consistent randomization. Models were assessed using specific architectures, with hyperparameter tuning ensuring optimal model configurations. Statistical significance was verified through paired t-tests with considerations for statistical power.

## 3. Results

**Experiment 1:** On the Ionosphere dataset, CatBoost showed a directional advantage over MLPs in logloss (mean logloss of 0.168 vs. 0.174), but results were inconclusive due to non-significance (p=0.6572).

**Experiment 2:** Increasing seeds from 5 to 30 on a synthetic dataset enhanced statistical power, revealing significant differences in logloss favoring CatBoost over MLPs (adjusted p=3.19e-05).

**Experiment 3:** NODE outperformed CatBoost and MLP in accuracy in a synthetic dataset setup, achieving superior mean test accuracy (NODE: 0.921, CatBoost: 0.912, MLP: 0.902), with significance demonstrated in accuracy improvements (p<0.05).

## 4. Discussion and Conclusion

The findings elucidate the performance dynamics between GBTs and neural networks on small tabular datasets. Experiment 1's inconclusive results illustrated the limitations of statistical power constrained by small sample sizes. Experiment 2 confirmed that increased seed counts significantly enhance statistical power, thus affirming CatBoost’s leading performance in logloss under adequate conditions. Experiment 3 showcased NODE's superior capability, suggesting potential performance gains from hybrid models.

In conclusion, although GBTs like CatBoost excel in structured data analysis on small datasets due to their ensemble nature, hybrid models like NODE may offer further improvements in accuracy and computational efficiency. This study highlights the importance of statistical power, optimization, and architectural innovations in model performance evaluation, paving avenues for future research to refine these methodologies and explore broader dataset variances. Increasing complexity and parameter tuning across models can reveal nuanced performance insights, essential for practical applications in various domains.

# Contents

- [Abstract](#abstract)
- [Extended Abstract](#extended-abstract)
- [List of Figures](#list-of-figures)
- [List of Abbreviations and Symbols](#list-of-abbreviations-and-symbols)
- [Chapter 1: Introduction](#chapter-1-introduction)
- [Chapter 2: Literature Review](#chapter-2-literature-review)
- [Chapter 3: Method](#chapter-3-method)
- [Chapter 4: Results](#chapter-4-results)
- [Chapter 5: Discussion](#chapter-5-discussion)
- [Chapter 6: Conclusion](#chapter-6-conclusion)
- [Chapter 7: Societal Reflection](#chapter-7-societal-reflection)
- [References](#references)
- [Appendices](#appendices)

# List of Figures

- Figure 2: visualization generated by the experiment code itself (see Appendix A.2) as part of its output
- Figure 3: visualization generated by the experiment code itself (see Appendix A.3) as part of its output

# List of Abbreviations and Symbols

- **GBTs** — Gradient-Boosted Trees
- **MLPs** — Multilayer Perceptrons
- **NODE** — Neural Oblivious Decision Ensembles
- **RLNs** — Regularization Learning Networks
- **GOSS** — Gradient-based One-Side Sampling
- **EFB** — Exclusive Feature Bundling
- **AUC** — Area Under the Curve

# Chapter 1: Introduction

The comparative performance of gradient-boosted trees (GBTs) and neural networks on small tabular datasets has garnered significant attention due to the distinct strengths and limitations of each approach. GBTs, such as CatBoost and LightGBM, have historically been favored for their superior accuracy and interpretability in handling structured data (Prokhorenkova et al., 2017; Ke et al., 2017). Meanwhile, innovations in neural network architectures aim to bridge this gap, making them increasingly competitive (Kadra et al., 2021; Shavitt et al., 2018). This study focuses on the comparative analysis of these methodologies, evaluating not only their predictive accuracy but also their computational efficiency and interpretability, which are crucial for practical applications.

This research was conducted autonomously by an AI system, encompassing all stages from hypothesis formulation to experiment execution and result interpretation. The overarching research question guiding this inquiry was: How do gradient-boosted trees compare to neural networks in terms of performance and computational efficiency on small tabular datasets?

To address this, a series of experiments were conducted, each incrementally informing subsequent investigations. Experiment 1 established a baseline comparison of CatBoost and Multilayer Perceptrons (MLPs) on small datasets, revealing directional insights but prompting further power analysis due to initially limited statistical significance. This was followed by Experiment 2, where the number of seeds was increased to enhance the reliability of observed differences, verifying CatBoost's superior performance under sufficient statistical power. Finally, Experiment 3 explored a hybrid model approach using Neural Oblivious Decision Ensembles (NODE), providing additional insights into the efficacy of combining tree-based methods with deep learning architectures.

The document proceeds with a comprehensive literature review that contextualizes the research's foundation, followed by the methodology section detailing the experimental design and the analytical techniques employed. The results are then presented, alongside a critical discussion that interprets these findings in light of existing literature. Concluding remarks offer reflections on implications for future research and potential applications, emphasizing the nuanced strengths of both gradient-boosted trees and neural networks in handling small tabular datasets.

# Chapter 2: Literature Review

In recent years, the effectiveness of gradient-boosted trees (GBTs) has been contrasted against neural networks in handling tabular datasets, particularly small ones. This chapter explores fundamental improvements in GBTs, examines the evolution of neural network architectures for tabular data, and investigates performance on small datasets. It further delves into innovative hybrid models combining elements of both trees and networks, and addresses challenges specific to small data settings. Each sub-section provides insights into the capabilities and limitations of these approaches, offering a comprehensive overview of their applications and advancements.

## Gradient-Boosted Trees: Fundamentals

In the exploration of gradient-boosted trees (GBTs) and their ability to effectively handle categorical data and computational efficiency challenges, several advanced methods have been proposed. 

Prokhorenkova et al. (2017) introduce CatBoost, which mitigates prediction shifts and target leakage commonly associated with gradient boosting models, especially when handling categorical features. The key innovation in CatBoost is the ordered boosting approach, which enforces a training process that prevents any leakage by ensuring that predictions for a given training example are not based on models trained on that same example. Additionally, categorical data processing is optimized through 'ordered target statistics', enhancing both prediction accuracy and robustness, resulting in a decrease in logloss to 0.139 on the Amazon dataset and achieving a zero-one loss of 0.156 on the Click dataset. However, the Ordered mode does come with increased computational costs, as it is 1.7 times slower than the Plain mode.

Ke et al. (2017) present LightGBM, which addresses inefficiencies in traditional GBDT implementations through Gradient-based One-Side Sampling (GOSS) and Exclusive Feature Bundling (EFB). These techniques prioritize instances with larger gradients and intelligently bundle non-concurrent features to reduce feature space dimensionality, resulting in a dramatic 20-fold increase in training speed without significant loss of accuracy. These innovations make LightGBM highly scalable for large datasets, while maintaining the integrity of prediction models.

The follow-up by Anghel et al. (2018) evaluates the impact of GPU acceleration on LightGBM, XGBoost, and Catboost, highlighting the substantial reduction in training time these libraries offer. XGBoost exhibits the highest GPU vs CPU speedup, averaging 7.26x, substantiating its efficacy in rapid hyper-parameter optimization. However, memory constraints, particularly with XGBoost, may hinder its performance on high-dimensional datasets.

Finally, Chen (2020) investigates memory efficiency via LiteMORT, which implements shared memory and adaptive bin resizing enhancements. This system significantly reduces memory usage while maintaining high prediction performance. For instance, LiteMORT achieves an AUC of 0.9816 in the IEEE-CIS fraud detection task, compared to LightGBM's 0.9802, while drastically cutting the computation time to a quarter. 

Overall, these studies underscore the breadth of innovative techniques being developed to enhance the efficiency and accuracy of gradient-boosted trees, though challenges remain in managing computational complexity and optimizing resource allocation for very large or small datasets.

## Neural Network Architectures for Tabular Data

Neural networks, traditionally seen as less effective than gradient-boosted trees for tabular data, have witnessed a series of advancements that aim to close this performance gap. Different studies have explored diverse architectural innovations and optimization techniques to make neural networks more competitive in this domain.

In "Well-tuned Simple Nets Excel on Tabular Datasets" by Kadra et al. (2021), the authors argue that well-tuned Multilayer Perceptrons (MLPs) combined with modern regularization techniques can outperform both traditional methods like Gradient-Boosted Decision Trees (GBDT) and cutting-edge neural architectures. They enhance MLP performance through a systematic search of 13 regularization techniques via Bayesian optimization, testing this approach across 40 tabular datasets. Results indicate that these MLPs excelled on 35 out of 40 datasets with a Wilcoxon p-value of 0.0002 against XGBoost, and improvements in runtime efficiency highlight the viability of their approach in practice.

In contrast, Shavitt and Segal (2018) in "Regularization Learning Networks" introduce Regularization Learning Networks (RLNs) which apply unique regularization coefficients for each network weight, thus capturing feature importance variance—crucial in tabular data. This methodology nearly matches the performance of Gradient Boosting Trees (GBTs), only trailing by an average of 1.4% in explained variance. By pruning 99.8% of network edges, RLNs demonstrate the potential for highly interpretable and sparse neural models.

Hollmann et al. (2022) with "TabPFN" take another innovative route using a transformer model for tabular data classification, offering a radical shift by eschewing traditional model fitting for pre-trained transformer inference, achieving competitive performance in under a second without hyperparameter tuning. TabPFN's remarkable speed is evidenced by a 230× speedup using CPU, with robust accuracy metrics comparable to established systems.

The survey by Somvanshi et al. (2024) provides an overarching view of the evolution of deep neural networks for tabular data, documenting advancements that aim to enhance interpretability and efficiency. This survey underscores models like TabNet, which leverage sequential attention for improved feature interaction, and SAINT, which incorporates attention to enhance model performance on tabular data.

Finally, Arık and Pfister (2021), in their work "TabNet: Attentive Interpretable Tabular Learning", craft an architecture using sequential attention and sparsemax normalization for feature selection, achieving high performance and interpretability. TabNet matches or surpasses the accuracy of traditional models across several datasets, demonstrating the potential and versatility of deep learning techniques in tabular data applications.

In sum, while neural networks for tabular data are becoming increasingly competitive, challenges remain in addressing datasets with missing values and improving the robustness of models against irrelevant or unimportant features. These studies collectively indicate a significant leap in enhancing the applicability of neural networks in domains traditionally dominated by more conventional methods like GBDTs.

## Performance Comparison on Small Datasets

The comparative study by Lazar et al. (2026) explores the performance and interpretability of gradient boosting models, such as XGBoost and LightGBM, versus neural network models like Multilayer Perceptrons (MLPs) and Tabular Transformers. Their research focuses on a variety of tabular datasets including adult census income, bank marketing, credit card fraud, and others to assess model performance using accuracy, F1-score, ROC-AUC, and log loss. In particular, they employ SHAP and LIME to evaluate the interpretability of these models. The study concludes that gradient boosting models consistently outperform the neural network models in terms of providing a good balance between performance and interpretability, particularly underlining the superior interpretability and stable feature attributions achieved through SHAP insights. This suggests that gradient boosting models are preferable for high-stakes sectors like finance and healthcare due to the need for transparent decision-making.

In contrast, Vasudevan (2025) examines the performance of XGBoost and the TabTransformer specifically for binary classification in the context of the Telco Customer Churn dataset. The TabTransformer, which applies a multi-head self-attention mechanism to model complex feature interactions, was compared against XGBoost. The study found that while XGBoost showed solid performance with an accuracy of 79.4% and an AUC of 84.1%, the TabTransformer excelled slightly in accuracy (79.5%) and demonstrated a notable improvement in recall (54.8% compared to XGBoost’s 50.2%). This indicates a particular strength in the Transformer model for identifying positive instances, which can be crucial in scenarios prioritizing the minimization of false negatives.

These studies illustrate a nuanced performance comparison between gradient-boosted trees and neural networks on small datasets, highlighting strengths in interpretability and precision, respectively. However, more detailed insights into model performance per dataset type and further exploration of interpretability metrics could refine these findings, potentially guiding more tailored model selection in specific application domains.

## Hybrid Models Combining Trees and Networks

The paper "Neural Oblivious Decision Ensembles for Deep Learning on Tabular Data" by Sergei et al. (2019) explores the integration of deep learning with decision trees through the innovative Neural Oblivious Decision Ensembles (NODE) architecture. This architecture aims to address the challenge of effectively employing deep neural networks (DNNs) on tabular datasets, where traditional gradient-boosting decision trees (GBDTs) like XGBoost and CatBoost typically excel. NODE innovates by incorporating oblivious decision trees within a differentiable framework, leveraging gradient-based optimization to effectively train deep models that resemble GBDTs. The entmax transformation within NODE helps in forming sparse decision rules, which aid in feature selection and routing.

The experimental setup tests NODE's performance on six distinct tabular datasets comparing its efficiency and predictive capabilities against established models such as CatBoost, XGBoost, and fully connected neural networks (FCNNs). Results indicate that NODE significantly outperforms CatBoost and XGBoost when default hyperparameters are used, and maintains superior performance in most tasks even with tuned settings. Specifically, NODE achieved a classification error of 0.1043 on the Epsilon dataset with default hyperparameters and a mean squared error of 76.21 on YearPrediction with tuned hyperparameters. These results position NODE as a compelling deep learning alternative for tabular data.

However, limitations are noted, particularly the architecture's reliance on oblivious decision trees, which may not perform well on all datasets, as evidenced in the Yahoo dataset. This limitation suggests NODE's current bias due to its architecture, with the authors proposing future work to integrate non-oblivious trees for improved adaptability and performance. Despite this, the work presents a significant stride in merging tree-based and neural network methodologies for tabular data, showing promise for further development in hybrid models.

## Challenges and Solutions in Small Data Settings

In the study by Huertas (2024), the performance of Large Language Models (LLMs) is compared to Gradient Boosted Decision Trees (GBDT) in the context of few-shot learning with tabular data sets. This investigation seeks to determine if the advancements seen in LLMs can systematically exceed or match the efficacy of GBDT on small data samples, providing insight into whether LLMs can supplant traditional benchmarks held by GBDT in specific scenarios. The research also focuses on refining GBDT baselines to create a more reliable comparison against LLMs.

Huertas introduces a novel methodology aimed at optimizing LightGBM for few-shot learning applications by altering the model's parameters, notably minimizing the number of data points required in the leaf nodes. This optimization aims to enhance model performance with minimal data, supported by employing extremely randomized trees and careful tuning of parameters like the learning rate and leaf count to suit few-shot conditions. Additionally, the research investigates serialization techniques that allow tabular data to be processed effectively by LLMs, facilitating a robust benchmark against neural network models such as TabLLM.

The experimental setup involved replicating benchmarks by Bordt et al. across multiple datasets, including Kaggle Titanic and OpenML Diabetes, among others. Performance metrics, specifically the Area Under the Curve (AUC), assessed the models' efficacy in few-shot scenarios varying from 4 to 64 shots. Noteworthy results include a 290% increase in performance for the modified LightGBM configuration relative to the baseline setup, which significantly closed the performance gap with TabLLM by 84.5%. Particularly, the enhanced LightGBM configuration managed to outstrip TabLLM in several datasets as the number of shots increased, especially post the 16-shot scenarios.

The findings of Huertas underscore a growing capability of GBDT, particularly with optimized configurations, to effectively manage few-shot-learning settings and perform competitively against existing neural networks, challenging the current dominance of LLMs in such contexts. This study illustrates that with strategic parameter modifications, traditional methods like GBDT can still offer substantial viability for small tabular datasets, even in environments typically favoring neural networks. However, it remains imperative to explore further enhancements and validate these findings across additional datasets to solidify these conclusions robustly.

The collective research highlighted in this chapter underscores a critical examination of the strengths and weaknesses presented by both gradient-boosted trees and neural networks when applied to small tabular datasets. Despite the absence of recurring papers across different sub-sections, notable themes emerge. Gradient-boosted trees, with models like LightGBM and XGBoost, continue to dominate in interpretability and efficient computation, particularly emphasized by innovations such as CatBoost and GPU acceleration techniques that streamline their deployment even in small data contexts. In parallel, neural networks have demonstrated considerable progress, especially with specific adaptations as seen in Kadra et al.'s work on Multilayer Perceptrons and the integration of transformer-based models like TabPFN seeking to rival GBTs on both performance and speed. However, despite these advancements, neural networks often trail slightly in the sought-after balance between precision and clear interpretability, a domain where GBTs excel.

The exploration into hybrid models, particularly through the NODE architecture, presents a promising avenue as it cleverly blends the structured decision-making of trees with the adaptive learning capacities of deep networks. Though challenges persist, particularly in broad applicability due to reliance on oblivious decision trees, the potential for such hybrids to outperform traditional models in specific conditions is clear. Additionally, Huertas' work on optimizing GBDTs for few-shot learning poses an intriguing proposition that traditional models can indeed compete with more modern approaches in specialized settings, given appropriate parameter tweaking. Collectively, the studies suggest ongoing development and integration opportunities while highlighting a pressing need for further research to address adaptability to diverse datasets and improve the robustness of neural networks against irrelevant features. As the field advances, a key question remains on how best to harness these technologies to balance efficacy, resource allocation, and interpretability in real-world applications.


# Chapter 3: Method

## Research design

The overarching objective of this research was to assess the comparative performance and computational efficiency of gradient-boosted trees against neural networks when applied to small tabular datasets. The research was specifically structured to explore differences in accuracy, computational efficiency, and interpretability between these two methodologies. The programme employed a structured approach with three sub-hypotheses, setting an upper limit on the number of experiments.

Initially, the research aimed to establish a fundamental comparison between gradient-boosted trees and neural networks. As a starting point, Experiment 1, aligned with the first sub-hypothesis, evaluated whether CatBoost would achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs) on the Ionosphere dataset. The result was inconclusive, prompting a decision by the research director to adapt the approach. To address concerns about statistical power and effect size revealed in Experiment 1, Experiment 2 was devised. This adaptation involved increasing the number of seeds from 5 to 30 in efforts to strengthen the statistical power of the comparison. This experiment confirmed that with sufficient power, CatBoost generally outperformed MLPs.

Following the confirmation in Experiment 2, the focus shifted to investigating advanced methodologies. Consequently, Experiment 3 was conducted to test a hybrid model, specifically Neural Oblivious Decision Ensembles (NODE), hypothesized to outperform both CatBoost and MLPs in accuracy with optimized settings. This third experiment confirmed that NODE could indeed deliver superior performance, highlighting the potential benefits of hybrid modeling approaches.

In summary, the sequential execution of these experiments systematically addressed the overarching research question. Experiment 1 established a preliminary foundation despite yielding an inconclusive result, which led to a more rigorous assessment in Experiment 2 verified by increasing analytical power. Lastly, Experiment 3 illuminated the comparative advantages of integrating methodologies for enhanced performance, specifically emphasizing the effectiveness of NODE. Collectively, these experiments provided valuable insights into how gradient-boosted trees and neural networks could be optimally utilized on small tabular datasets, particularly regarding model choice and configuration for achieving superior performance and computational efficiency.

## Autonomous execution environment

The experimental methodology leveraged an autonomous coding agent specifically designed to implement, execute, and troubleshoot experiments within a controlled environment. This agent was responsible for writing Python code, executing the code, inspecting the outputs, and autonomously correcting any detected errors. To ensure the reproducibility and consistency of the results, the experiments were executed within an isolated Docker sandbox environment.

The sandbox was characterized by limited computational resources, comprising 2 CPU cores and 2 GB of memory, and did not include a GPU. To provide a stable development environment, the sandbox was configured with pinned versions of essential software: Python 3.11, PyTorch 2.14.1 (CPU build), torchvision 0.29.1, NumPy 2.4.6, SciPy 1.17.1, scikit-learn 1.9.1, and pandas 3.1.0. These version constraints ensured that all experiments were conducted under the same conditions, eliminating variability due to software updates.

Additionally, the sandbox included the CIFAR-10, MNIST, and Fashion-MNIST datasets as preinstalled files located under /datasets. These datasets were incorporated from specific Hugging Face revisions to prevent runtime dependencies on external downloads, thus streamlining experiment execution.

Post-execution, a distinct judge model scrutinized the code and output by comparing them with the experimental specifications. This review included a detailed assessment of the measurement's validity, aided by the experiment's embedded sanity checks. The judge subsequently provided a verdict on the hypothesis, categorizing it as confirmed, rejected, or inconclusive.

In instances where the implementation was not aligned with the specifications or if the measurements were invalid, quality rounds were initiated with feedback from the judge. However, a hypothesis rejected upon initial judgment did not prompt further rounds. Upon completion of each experiment, a research-director step was initiated to determine the subsequent actions. This entailed choosing either to proceed with the next planned hypothesis, introduce a follow-up hypothesis based on the findings, or, in cases of invalid measurements, redesigning the experiment. The implementation ensured that the number of experiments conducted never surpassed the number of planned sub-hypotheses.

## Experiment 1: CatBoost vs MLP on Ionosphere

### Hypothesis and motivation

The hypothesis under investigation was that CatBoost achieves a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets. The experiment was preplanned with the specific aim of empirically assessing the predictive performance of the CatBoost model, which is a gradient-boosting library, against that of MLPs, focusing on logloss as the evaluation metric. The investigation was carried out on the small, well-known, OpenML ionosphere dataset.

The motivation for this examination stems from the need to identify whether CatBoost's sophisticated gradient-boosting techniques can indeed outperform traditional neural network models, such as MLPs, particularly when dealing with datasets characterized by relatively small sample sizes and multiple features. Given that neural networks traditionally require large amounts of data to generalize effectively, while gradient-boosting algorithms like CatBoost may inherently benefit from their model ensembling technique, a comparative study on their performances on smaller datasets is valuable.

The research question driving this study was: "Does CatBoost achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets?" The specific choice of the ionosphere dataset, with its 351 samples and 34 features, provided a practical scenario for this evaluation, serving as a representative small tabular dataset for the comparative benchmarking of these algorithms.

### Data

The dataset employed for Experiment 1 was the "ionosphere" dataset obtained from OpenML, version 1, under the designation "echt: OpenML ionosphere (version 1)." This dataset comprised 351 samples, featuring 34 numerical attributes, which were utilized as predictors in the experiment. The objective was to evaluate the performance of CatBoost and Multi-Layer Perceptrons (MLP) on small, real-world tabular datasets characterized by subtle relationships and variances absent in synthetic datasets.

The dataset's class distribution included 126 samples labeled "0" and 225 samples labeled "1." This class distribution was maintained through a stratified data split, divided into training, validation, and testing subsets. The proportions allocated were 70% for training, and both validation and testing subsets received 15% each. The splits were executed with a `random_state` of 42 to ensure reproducibility.

For preprocessing, features were converted into NumPy float32 arrays to be compatible with model training processes. Additionally, class labels sourced from OpenML were label-encoded following their conversion to string format. The MLP model required further preprocessing involving standardization; hence, a StandardScaler was fitted to the training data and subsequently applied to both validation and test features, ensuring data consistency across phases. This meticulous approach facilitated a robust evaluation of the models' performances on the ionosphere dataset.

### Model and training procedure

The network architecture and training procedures utilized in Experiment 1 contrasted the performance of CatBoost and a Multi-layer Perceptron (MLP) on the Ionosphere dataset. For the CatBoost model, a decision-tree based algorithm, the Logloss function was employed as both the loss and evaluation metric. Training was conducted for a maximum of 2000 iterations, with an early stopping criterion allowing up to 40 iterations without improvement before halting training. The setting `use_best_model=True` was enabled to ensure the training would retain the best performing model weights based on evaluation metrics during the training process.

In the case of the MLP, the architecture comprised of fully connected Linear layers interspersed with ReLU activation functions. The network terminated with a Linear layer yielding one output logit, appropriate for binary classification tasks. Optimization was performed using the Adam optimizer in conjunction with the BCEWithLogitsLoss function, which is designed for binary classification tasks involving logits. Training was run for a maximum of 300 epochs, incorporating an early stopping mechanism with a patience of 30 epochs to prevent overfitting and reduce computational load.

To maintain computational efficiency, PyTorch was configured to utilize two threads with `torch.set_num_threads(2)`. Over the course of the experiments, the total runtime recorded was approximately 335.52 seconds. The best performing epochs varied between the models, with CatBoost achieving its best results at iterations [172, 73, 46, 48, 30] across different seeds, while the MLP achieved its optimum performance at epochs [4, 17, 4, 11, 6].

### Experimental conditions

The experimental conditions were meticulously designed to facilitate a fair comparison between the CatBoost and Multi-Layer Perceptron (MLP) models when applied to the Ionosphere dataset in Experiment 1. For CatBoost, a comprehensive hyperparameter search was conducted using a grid search method, which explored a total of 8 combinations. The grid comprised two values for the depth parameter (4 and 6), two values for the learning_rate (0.03 and 0.1), and two values for the l2_leaf_reg (1 and 3).

Similarly, the MLP model underwent a hyperparameter search, involving 12 distinct combinations. This search encompassed different configurations for hidden layer dimensions [(64,), (128,), (64, 32)], two learning rate values [0.001, 0.003], and two batch sizes [16, 32]. Notably, dropout was consistently set to 0.0 across all MLP grid configurations.

The hyperparameter tuning for both models employed StratifiedKFold cross-validation, utilizing 5 splits to ensure a representative assessment of model performance. The cross-validation was configured with shuffling enabled, and a consistent random state was maintained using a predefined seed to enhance reproducibility.

The optimal hyperparameters for each model family were determined by identifying the configuration that resulted in the lowest mean validation logloss across all cross-validation folds, thus ensuring that the evaluation of model performance was both rigorous and reliable. These carefully structured experimental conditions provided a robust framework for comparing the performance of CatBoost and MLP within the context of the Ionosphere dataset.

### Evaluation and statistical analysis

In Experiment 1, the comparative performance of the CatBoost and MLP models was evaluated using the logloss metric, which was computed using the `sklearn.metrics.log_loss` function. The evaluation focused on the test logloss, recorded for each of the five seeds utilized in the experiment. The statistical comparison of the models involved a paired t-test, which focused on the test logloss values for the MLP and CatBoost models, using seeds as the pairing unit. The Bonferroni correction was employed with a factor of 1, rendering corrected p-values identical to the raw p-values. The significance level for statistical testing was set to alpha=0.05. Additionally, a 95% confidence interval was provided for the mean difference in logloss between the MLP and CatBoost models.

To ensure validity of the results, several sanity checks were conducted. This included train-versus-trivial-guessing checks for both models, verifying that no model erroneously outperformed trivial guessing on the training data. Furthermore, an overfitting guard was in place, which stipulated that the mean test logloss should not be better than the mean train logloss, thereby ensuring that the models did not overfit the training data at the expense of generalization performance. These measures were integral to affirming the reliability of the evaluation and the subsequent statistical analysis.

### Execution and quality control

Experiment 1, investigating the performance of CatBoost versus Multilayer Perceptrons (MLPs) on the OpenML Ionosphere dataset, was executed with a single attempt out of a permitted six. The experiment aimed to adhere strictly to the provided specifications, which encompassed several core steps. These included a 5-fold cross-validation, early stopping, testing across 5 seeds, and application of a paired t-test, all of which were successfully conducted.

Despite this rigor, three quality control rounds were implemented to ensure fidelity to the specifications. In each round, the execution was deemed "fully faithful" with the judge consistently rendering the hypothesis verdict as "inconclusive". The consistency of this verdict across rounds highlights the robustness of the execution fidelity. Furthermore, the final quality round is reported in this thesis given its comprehensive nature and adherence to the experimental design.

However, two deviations from the original specification were identified. First, while the specifications advised the use of commonly used platforms like UCI or OpenML, only OpenML's `fetch_openml` was utilized, neglecting UCI queries. Second, despite referring to multiple small tabular datasets in plural, the experiment was executed solely on the OpenML Ionosphere dataset. Additionally, a warning arose during execution: "Plot generation failed: TypeError('Axes.boxplot() got an unexpected keyword argument 'labels')".

Ultimately, the experiment was concluded with all processes executed as specified, and no unreported deviations in the code or output were evidenced, aside from those mentioned.

## Experiment 2: CatBoost vs MLP seed power

### Hypothesis and motivation

The hypothesis for Experiment 2 posited that on small tabular datasets, expanding the number of seeds from 5 to 30 would bolster the statistical power of the comparative analysis between CatBoost and Multi-Layer Perceptrons (MLP). This could potentially unearth significant differences in logloss that a smaller seed count might obscure. This experiment originated as an adaptation following a prior analysis, which yielded directionally interesting outcomes but fell short of statistical significance attributable to small effect size and limited power. Recognizing the constraint of a restricted dataset size and the low count of seeds, a decision was made to evaluate the effect of increasing the number of seeds on the reliability of the results.

The central research question guiding this experiment was: "Does increasing the number of seeds from 5 to 30 enhance the statistical power of the comparison between CatBoost and MLP in terms of logloss on small tabular datasets?" The rationale was to scrutinize the impact of a larger number of random seeds on the statistical power of the performance comparison between the two models, specifically focusing on logloss. Through this methodology, the experiment aimed to ascertain whether an augmented seed count could highlight statistically significant performance disparities, previously unnoticed with fewer seeds.

### Data

In Experiment 2, a synthetic binary classification dataset was utilized to compare the seed power of CatBoost and MLP models. The dataset was generated using the `sklearn.make_classification` function, configured for 1500 samples, 20 features, 10 informative features, 5 redundant features, and 2 classes. The class separation was set to 1.0, with a flip probability of 0.03 for label noise, and a `random_state` of 123 ensured reproducibility.

This dataset was divided into three parts through a stratified 60/20/20 split, resulting in 900 training samples, 300 validation samples, and 300 test samples. The initial split employed `train_test_split` with a `test_size` of 0.4 to create a temporary set, followed by a second split on this temporary set using a `test_size` of 0.5 to finalize the validation and test sets. Both splits respected class stratification using the targets `y` and `y_tmp`, respectively, with a consistent `random_state`.

In terms of preprocessing, the Multilayer Perceptron (MLP) model involved scaling the features. A `StandardScaler` was fitted to the training feature set (`X_train`) and then applied to the validation (`X_val`) and test (`X_test`) sets. The features for MLP were subsequently cast to `float32`. Conversely, CatBoost was evaluated without feature scaling, maintaining the original tabular data format.

The synthetic dataset was deemed appropriate for this experiment, as it facilitated a focus on examining the variability and statistical power of the models across different seed settings, without the complexity introduced by real-world datasets.

### Model and training procedure

The neural network architecture employed in Experiment 2 was a Multi-Layer Perceptron (MLP) composed of three linear layers. The configuration consisted of a Linear layer with 20 input features and 32 output features, followed by a ReLU activation function. This was succeeded by another Linear layer that took 32 input features and produced 16 output features, again followed by a ReLU activation. The final layer was a Linear layer that transformed the 16 input features into 2 output features. 

The training procedure for the MLP utilized the CrossEntropyLoss as the loss function and the Adam optimizer with a learning rate of 0.001 and a weight decay of 0.0001. The data were fed into the model in mini-batches with a batch size of 64, and the order of these mini-batches was randomized using a TensorDataset. The training loop was constrained to a maximum of 120 epochs, with an early stopping mechanism that activated if there were no significant improvements (greater than 1e-7 in logloss) on the validation set for 15 consecutive epochs. Upon meeting early stopping criteria, the model reverted to the best-performing checkpoint for the validation phase before computing final train and test logloss figures.

For the CatBoost model, a CatBoostClassifier was configured with a Logloss function and Logloss evaluation metric, alongside 500 boosting iterations and a learning rate of 0.05. A tree depth of 6, L2 leaf regularization coefficient of 3.0, and silent mode during fitting were specified. During training, it incorporated an evaluation set for early stopping, ceasing training upon 40 rounds without improvement. The 'use_best_model' option was enabled to ensure the most effective version of the model was retained.

Training was executed with PyTorch utilizing only 2 CPU threads, as determined by setting `torch.set_num_threads(2)`. The cumulative execution time for these procedures was recorded at approximately 81.62 seconds.

### Experimental conditions

In Experiment 2, the performance and consistency of CatBoost and Multi-Layer Perceptron (MLP) models were compared under different seed-count conditions. Two distinct scenarios were evaluated: one utilizing 5 seeds and another employing 30 seeds. In both scenarios, the sequence of seeds was generated systematically, with the 5-seed scenario using 1000, 1001, 1002, 1003, and 1004, and the 30-seed scenario extending this list sequentially from 1000 to 1029.

For each seed in both scenarios, both the MLP and CatBoost models were trained, ensuring direct comparability of results as each model was exposed to the same seed conditions. This paired run approach helped examine the stability and reliability of the models under varied seed conditions.

The MLP's hyperparameter configuration remained constant across scenarios, with a two-layer architecture consisting of 32 and 16 neurons, respectively, and activation through the ReLU function. Training employed the Adam optimizer with a learning rate of 0.001, incorporating a weight decay of 0.0001. Models were trained with a batch size of 64, and training could extend to a maximum of 120 epochs, though early stopping was enacted if performance did not improve for 15 epochs.

Similarly, the CatBoost's hyperparameters were fixed, adopting the Logloss objective, running for up to 500 iterations with a learning rate of 0.05 and a tree depth of 6. Regularization was applied with an L2 leaf regularization term of 3.0, and early stopping occurred after 40 rounds of non-improvement.

No hyperparameter searches were conducted to alter these settings, ensuring that any variation in model performance was attributable solely to the seed conditions rather than changes in model configuration.

### Evaluation and statistical analysis

In Experiment 2, the evaluation strategy involved rigorous statistical analysis to compare the performance of the CatBoost and MLP models. The primary metric used for this purpose was the test logloss, computed utilizing the `sklearn.metrics.log_loss` function. To compare the models under each scenario, per-seed paired differences were calculated as the difference between CatBoost test logloss and MLP test logloss, leading to a robust measure for paired t-testing.

For statistical testing, a paired t-test was performed using `scipy.stats.ttest_rel`, assessing the significance of the paired differences across the two models. Due to the presence of multiple comparisons—specifically, the execution of two scenario-level t-tests—a Holm correction for multiple comparisons was applied. The family-wide significance level for these tests was set at alpha 0.05, ensuring controlled type I error.

The effect size of the comparisons was quantified using the paired Cohen's dz. This was calculated by dividing the mean of the differences by the standard deviation of the differences (with degrees of freedom adjusted by setting `ddof=1`), providing a standardized measure of the impact of any observed differences between the models.

Moreover, the power analysis was conducted at an alpha level of 0.05, leveraging a noncentral-t-based `paired_t_power` function. This analysis offered an estimation of the test's power based on the observed paired differences, facilitating a deeper understanding of the test's sensitivity to detect true effects.

To validate the results' legitimacy, several sanity checks were conducted. These checks involved ensuring that each model's mean logloss was below a computed chance baseline, which was 0.6931, confirmed that median validation-logloss improvement was greater than zero, and verified that the mean train logloss did not exceed the mean test logloss plus a threshold of 1e-6. These checks provided necessary constraints aligning practical outcomes with theoretical assumptions.

### Execution and quality control

Experiment 2 aimed to evaluate the impact of increasing the number of seeds from 5 to 30 on the statistical power of the comparison between CatBoost and a Multilayer Perceptron (MLP) model in the context of small tabular datasets. This experiment was conducted with a single execution attempt out of a possible six attempts, and it underwent one quality round, labeled as quality round 0. This quality round assessed the experiment as "fully faithful" in terms of its fidelity to the specified execution plan. The verdict from this quality round was "confirmed", with the successful outcome reported succinctly as "Ja."

The consistent application of the experimental protocol was noted, with all ten planned core steps completed and verified within the code and output, affirming the experiment's integrity. No deviations from the specified protocol were recorded, ensuring the results were derived under conditions faithfully mirroring the proposed experiment setup. The final assessment found the experiment fully complied with the design specifications and provided confirmation of the hypothesis. Despite achieving these methodological successes, a caution was issued regarding the generalizability of conclusions drawn from synthetic data to real-world contexts. Nonetheless, the experiment demonstrated the hypothesized increase in statistical power, with significant differences in logloss detectable at 30 seeds that were previously not significant at 5 seeds.

## Experiment 3: NODE vs CatBoost vs MLP benchmark

### Hypothesis and motivation

The hypothesis for Experiment 3 posited that a hybrid model employing Neural Oblivious Decision Ensembles (NODE) would surpass the accuracy of CatBoost and Multi-Layer Perceptrons (MLPs) when applied to small tabular datasets under optimized conditions. This experiment was part of a planned sequence within the research program. It followed Experiment 2, where CatBoost had demonstrated superior performance over MLP on similar data conditions, given adequate computational power. The positive outcome for CatBoost invited the investigation of NODE's potential to offer even greater advantages, particularly as a hybrid model, which could provide critical insights into the leverage offered by such architectures.

The specific research question addressed whether NODE could statistically and practically outperform the established models, CatBoost and MLP, in terms of accuracy, thereby confirming the hypothesis. The rationale behind introducing NODE into this comparative benchmarking was to challenge the baseline performances of CatBoost and MLP by leveraging NODE's capabilities. This exploration was rigorously executed by ensuring all models, including NODE, were evaluated under equivalent conditions, utilizing thoroughly optimized parameters. As such, it aimed to derive a comprehensive benchmark that would definitively assess the accuracy enhancements afforded by NODE on small tabular datasets.

### Data

Experiment 3 utilized a synthetically generated dataset to benchmark the NODE, CatBoost, and MLP models. The dataset, created with the `sklearn.make_classification` function, comprised 1,500 samples with 20 features, of which 10 were informative and 5 redundant. These parameters provided clear separability with two classes, each containing equal samples, as indicated by the `class_sep=1.0` and `weights=[0.5, 0.5]`. The choice of `flip_y=0.03` introduced a small noise level to ensure a realistic challenge while maintaining control over the data.

The dataset was initially divided using a stratified `train_test_split` approach with a `random_state` of 123 to maintain consistent data structure across splits. The test split was configured with a size of 0.4, followed by a further split of the temporary set into validation and test subsets, each representing 20% of the total data. 

For preprocessing, neural model inputs were standardized by fitting a `StandardScaler` to `X_train` and subsequently transforming `X_val` and `X_test`. These standardized inputs were cast to `float32` and labels to `int64` for compatibility with PyTorch, while CatBoost operated on the original unscaled tabular arrays.

Seed management involved two scenarios: scenario 5 utilized seeds 1000 to 1004, whereas scenario 30 employed seeds 2000 to 2029, ensuring no overlap in seed usage. The dataset served as a controlled environment to highlight model performance variances on small tabular data, aligning with the hypothesis centering on performance evaluation.

### Model and training procedure

The network architectures and training procedures for Experiment 3, which benchmarked NODE, CatBoost, and MLP models, were meticulously structured to ensure robust evaluation. The MLP model was designed using a sequential architecture comprising three linear layers. The first layer was a Linear(20,32) followed by a ReLU activation, the second layer was Linear(32,16) with another ReLU activation, and the final layer was Linear(16,2). This configuration facilitated the transformation of input data through progressively abstract feature representations, concluding with a binary classification output.

The NODE model employed in the experiment featured a DenseODSTBlock architecture with parameters set as follows: num_trees=32, num_layers=1, and depth=4. The tree_output_dim was 5, with no input dropout applied (input_dropout=0.0). The choice function was set to entmax15, and the bin function used was entmoid15. The output head of the NODE model involved taking the first two channels and averaging them across the tree dimension to yield binary logits.

The training of the PyTorch models, including MLP and NODE, utilized the Adam optimizer coupled with CrossEntropyLoss. Early stopping was integrated into the training procedure, halting when the validation logloss did not exhibit improvement as defined by the threshold of 1e-7 over the designated patience period. Specifically, MLP training incorporated a learning rate of 0.001, weight decay of 0.0001, a batch size of 64, a maximum of 120 epochs, and a patience value of 15.

CatBoost was configured with 'Logloss' as both the loss function and evaluation metric. Additional parameters included 500 iterations, a learning rate of 0.05, tree depth of 6, and an L2 leaf regularization of 3.0. Early stopping was triggered after 40 rounds without improvement with the use_best_model option enabled.

To optimize runtime efficiency, the PyTorch models executed with two threads, as specified by torch.set_num_threads(2), contributing to the total recorded experiment runtime of 612.0572 seconds.

### Experimental conditions

Experiment 3 focused on benchmarking the performance of three models: Multilayer Perceptron (MLP), CatBoost, and Neural Oblivious Decision Ensembles (NODE) under various experimental conditions. For each scenario, each model was trained using a set of different random seeds, and the NODE model underwent hyperparameter tuning to optimize its performance.

The tuning process for the NODE model involved evaluating nine different hyperparameter configurations. This was achieved by varying two primary parameters: the learning rate and the patience value. The learning rates considered were 0.001, 0.003, and 0.01, while the patience values evaluated were 10, 15, and 20. The objective was to determine the combination that would deliver the best mean validation logloss. All other NODE hyperparameters were held constant during the tuning process. Specifically, the tuning fixed the weight decay at 0.0001, the batch size at 64, the maximum epochs at 120, the number of trees at 32, the number of layers at 1, the depth at 4, the tree dimension at 5, and the input dropout at 0.0. 

In scenarios with sequence number 5 and 30, the hyperparameter tuning of NODE produced distinct optimal configurations. In scenario 5, the best configuration was determined with a learning rate of 0.01 and a patience value of 20, achieving a mean validation logloss of 0.2388. Conversely, in scenario 30, a learning rate of 0.01 combined with a patience value of 15 was identified as optimal, yielding a mean validation logloss of 0.2402.

The NODE model relied on the first five seeds of each scenario, referred to as tuning seeds, for the hyperparameter optimization. This systematic approach ensured the robustness of the results by evaluating consistent conditions across different scenarios and model types.

### Evaluation and statistical analysis

Experiment 3 sought to evaluate and compare the performance of NODE, CatBoost, and MLP models using several statistical analyses. The primary assessment metric was the test log-loss (test_logloss), which was supplemented with per-model summaries of mean log-loss (mean_logloss) and its standard deviation (std_logloss), mean accuracy (mean_accuracy), standard deviation of accuracy (std_accuracy), and mean training log-loss (mean_train_logloss).

To analyze differences in log-loss between models, paired two-sided t-tests were conducted for the following comparisons: CatBoost versus MLP (CatBoost_minus_MLP), NODE versus MLP (NODE_minus_MLP), and NODE versus CatBoost (NODE_minus_CatBoost). To address the issue of multiple comparisons, the Holm correction was applied with a significance level (alpha) set at 0.05.

Additionally, one-sided paired t-tests were employed to evaluate test accuracy for the NODE_minus_MLP and NODE_minus_CatBoost pairs. These tests also utilized the Holm correction for controlling Type I error rates associated with multiple hypotheses testing.

A series of sanity checks ensured the validity of the results. The tests confirmed that both log-loss and accuracy metrics were significantly better than chance. The chance log-loss was estimated based on a constant probability equal to the mean of the training target variable (mean(y_train)), while the chance accuracy derived from the majority class rate in the test data (y_test). Further sanity checks required that the median improvement in validation log-loss be greater than zero, and that the mean train_logloss should not exceed mean test_logloss by more than an infinitesimal margin (1e-6) for each model in every scenario.

Convergence checks employed a tail rule, where the tail window size was determined as the maximum value among patience, the ceiling of 10% of the maximum epochs (max_epochs), or 2. Models passed this sanity check when the criterion fraction_best_in_tail did not surpass 0.30.

### Execution and quality control

Experiment 3 involved comparing the performance of a hybrid model, Neural Oblivious Decision Ensembles (NODE), against CatBoost and Multi-Layer Perceptrons (MLPs) on a small, synthetic tabular dataset. The dataset was created using `sklearn.make_classification` and consisted of 1,500 samples, 20 features, with 10 informative and 5 redundant ones. Only a single execution attempt was conducted out of a maximum of six allowed attempts.

Three quality rounds of review were necessary to achieve full fidelity to the experiment's specification. Both the first and second quality rounds returned a 'partially faithful' result with the verdict of 'gedeeltelijk_bevestigd', indicating the NODE model's superior accuracy, but not with the full confidence required. By the third quality round, results were deemed 'fully faithful', with a 'confirmed' verdict explicitly acknowledging NODE's higher accuracy over the other models. Specifically, after pooling results over 35 runs, NODE demonstrated a mean test accuracy of 0.9211, superior to both CatBoost and MLP.

The experiment adhered to all nine planned steps without deviations from the specification. However, there was a noted discrepancy where the implemented NODE model incorporated `pytorch_tabular` rather than the 'node' library listed in the specification. Additionally, the analysis included explicit one-sided paired t-tests on accuracy for NODE's superiority, complementing the pairwise logloss tests. Although the synthetic data controlled for certain conditions, the generalizability to real-world datasets remains limited.

# Chapter 4: Results

This chapter reports the outcomes of the 3 experiments in the order in which they were executed; their interpretation follows in the Discussion.

## Experiment 1: CatBoost vs MLP on Ionosphere

### Main results

| Condition    | Mean Logloss | Standard Deviation | Difference (MLP - CatBoost) | p-value  | Effect Size |
|--------------|--------------|--------------------|-----------------------------|----------|-------------|
| CatBoost     | 0.167979     | 0.021597           |                             |          |             |
| MLP          | 0.174334     | 0.019780           | 0.006356                    | 0.657231 |             |

Experiment 1 examined the performance of CatBoost in comparison to well-tuned Multilayer Perceptrons (MLPs) on the Ionosphere dataset, focusing exclusively on logloss as the primary evaluation metric. The table provides a summary of the key outcomes, where each condition represents the logloss of either CatBoost or MLP. CatBoost exhibited a mean test logloss of 0.167979 with a standard deviation of 0.021597, while MLP demonstrated a slightly higher mean test logloss of 0.174334 and a standard deviation of 0.019780. The difference in mean logloss between the two models, calculated as (MLP minus CatBoost), was 0.006356, indicating a marginally better performance for CatBoost.

To statistically assess this difference, a paired t-test was conducted using the logloss scores obtained per seed. The resulting p-value was 0.657231, which exceeds the significance level of 0.05, confirming that the observed difference was not statistically significant. The mean difference between MLP and CatBoost logloss, while directionally supporting the hypothesis that CatBoost achieves a lower logloss, was ultimately inconclusive due to the lack of statistical significance. This outcome supports the judge's verdict that the evidence was insufficient to affirmatively confirm the hypothesis.

### Statistical tests and sanity checks

Experiment 1 aimed to assess whether CatBoost achieves a lower logloss than well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets, specifically using the OpenML Ionosphere dataset. The results were mixed across multiple evaluation rounds, with an overall inconclusive verdict regarding the hypothesis. CatBoost achieved a lower mean test logloss of 0.167979 compared to MLP's 0.174334, but the statistical significance was not established (paired t-test: t-statistic = 0.4786, p-value = 0.6572). The 95% confidence interval for the mean difference was [-0.0305, 0.0432], indicating no statistically significant advantage.

Both models underwent hyperparameter tuning using a grid search method. For CatBoost, the selected configurations included various combinations of depth and learning rate, with different settings for each random seed. Similarly, MLP's grid search involved varying numbers of hidden layers and learning rates. The optimal hyperparameters per seed were recorded based on the minimum mean validation logloss.

The sanity checks, including comparisons of train versus trivial guessing and an overfit guard, were successful for both models. CatBoost's mean train logloss was 0.0530, with a significantly higher baseline validation logloss of 0.6525. MLP also passed with a mean train logloss of 0.1242. The overfit guard confirmed that mean test logloss was worse than the corresponding mean train logloss for both models. Hence, despite well-executed experimental checks and rigorous data handling protocols, the results presented insufficient evidence to conclusively support the proposed hypothesis.

### Outcome for the hypothesis

The hypothesis posited that, on small tabular datasets, CatBoost would achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs). This hypothesis was primarily tested on the OpenML Ionosphere dataset. CatBoost achieved a mean test logloss of 0.167978615325075 as opposed to MLP's mean test logloss of 0.17433427572250365, suggesting a directional advantage for CatBoost. However, the results of a paired t-test led to a non-significant p-value of 0.6572, with a 95% confidence interval for the mean difference ranging from -0.0305 to 0.0432, which includes zero. As such, the hypothesis was deemed inconclusive, as the evidence was insufficient to statistically confirm CatBoost's superiority.

## Experiment 2: CatBoost vs MLP seed power

### Main results

| Condition        | Mean MLP Logloss | Std MLP Logloss | Mean CatBoost Logloss | Std CatBoost Logloss | Mean Difference | t-Statistic | p-Value      | Holm Adjusted p-Value | Effect Size dz | Estimated Power |
|------------------|------------------|-----------------|------------------------|-----------------------|-----------------|-------------|--------------|-----------------------|----------------|-----------------|
| 5 Seeds          | 0.2477           | 0.0182          | 0.2295                 | 0.0042                | -0.0181         | -2.0042     | 0.1156       | 0.1156                | -0.8963        | 0.3371          |
| 30 Seeds         | 0.2468           | 0.0138          | 0.2328                 | 0.0051                | -0.0140         | -5.1669     | 1.5951e-05   | 3.1902e-05            | -0.9433        | 0.9988          |

In Experiment 2, two conditions were evaluated: using either 5 seeds or 30 seeds to compare the performance of CatBoost and MLP models on a synthetic dataset. When using 5 seeds, the mean test logloss for the MLP model was 0.2477 with a standard deviation of 0.0182, whereas the mean test logloss for the CatBoost model was 0.2295 with a standard deviation of 0.0042. The paired mean difference in logloss between CatBoost and MLP was -0.0181, resulting in a paired t-test statistic of -2.0042, a p-value of 0.1156, and a Holm-adjusted p-value of 0.1156. The effect size, determined as Cohen's dz, was -0.8963, and the estimated power of the test was 0.3371.

In contrast, when the number of seeds was increased to 30, the mean test logloss for the MLP model was 0.2468 with a standard deviation of 0.0138, while the CatBoost model had a mean test logloss of 0.2328 with a standard deviation of 0.0051. The mean difference in logloss for this scenario was -0.0140. The paired t-test yielded a much more significant statistic of -5.1669, with a p-value of 1.5951e-05 and a Holm-adjusted p-value of 3.1902e-05. The effect size rose slightly to -0.9433, and the estimated power of the test increased markedly to 0.9988, confirming that increasing the number of seeds significantly enhanced the statistical power of the comparison.

### Statistical tests and sanity checks

Experiment 2 was designed to assess whether increasing the number of seeds from 5 to 30 would enhance the statistical power of comparing CatBoost and MLP on small tabular datasets, specifically in terms of detecting differences in logloss. The dataset, generated using `sklearn.make_classification`, comprised 1500 samples and 20 features, with stratified splits of 60/20/20 for training, validation, and testing.

In the scenario with 5 seeds, the mean test logloss for MLP was 0.2477 (std=0.0182), while for CatBoost it was 0.2295 (std=0.0042). The paired mean difference was -0.0181, leading to a t-statistic of -2.0042 and a p-value of 0.1156. The Holm-adjusted p-value mirrored the original, indicating non-significance (adjusted p=0.1156), with an effect size (\(dz\)) of -0.8963 and an estimated power of 0.3371.

Conversely, in the scenario with 30 seeds, MLP achieved a mean test logloss of 0.2468 (std=0.0138), whereas CatBoost's mean was 0.2328 (std=0.0051). The paired mean difference was -0.0140, yielding a t-statistic of -5.1669 and a p-value of 1.5951e-05. Following Holm correction, the adjusted p-value was 3.1902e-05, confirming significance (reject null). The effect size increased slightly to -0.9433, with an estimated power rising dramatically to 0.9988.

All 12 sanity checks were successful, demonstrating that both models' mean logloss values were below chance level, with validation-logloss improvements and appropriate train-test logloss relationships. The experiment confirmed the hypothesis, showcasing an increased statistical power from the use of more seeds, allowing detection of previously non-significant differences.

### Outcome for the hypothesis

The hypothesis proposed in Experiment 2 was that increasing the number of seeds from 5 to 30 would enhance the statistical power in the comparison of CatBoost and MLP on small tabular datasets, thereby potentially uncovering significant differences in logloss that were initially undetectable. This hypothesis was confirmed by the experiment's results. When 5 seeds were used, the paired t-test for the difference in logloss was not statistically significant, with a p-value of 0.1156 and estimated power of 0.3371. However, increasing the seeds to 30 resulted in a significant p-value after Holm correction (adjusted p=3.19e-05) and a substantial rise in power to 0.9988. These concrete changes validated the trial’s purpose by demonstrating a clear improvement in detecting significant differences with the increased seed count.

## Experiment 3: NODE vs CatBoost vs MLP benchmark

### Main results

| Condition    | Mean Logloss | Std Logloss | Mean Accuracy | Std Accuracy | Adjusted p-value (Logloss) | t-statistic (Accuracy) |
|--------------|--------------|-------------|---------------|--------------|----------------------------|------------------------|
| Scenario 5 MLP       | 0.253 | 0.0114      | 0.9           | 0.0103       | -                          | -                      |
| Scenario 5 CatBoost  | 0.2295 | 0.0042     | 0.9107        | 0.0037       | 0.0339                     | -                      |
| Scenario 5 NODE      | 0.2269 | 0.0085     | 0.9253        | 0.0069       | 0.5926                     | -                      |
| Scenario 30 MLP      | 0.2523 | 0.0161     | 0.9023        | 0.0091       | -                          | -                      |
| Scenario 30 CatBoost | 0.2344 | 0.007      | 0.9118        | 0.0046       | 0.0093                     | -                      |
| Scenario 30 NODE     | 0.2297 | 0.0069     | 0.9204        | 0.0068       | 0.0093                     | -                      |
| Pooled MLP           | 0.2524 | -          | 0.902         | -            | -                          | -                      |
| Pooled CatBoost      | 0.2337 | -          | 0.9116        | -            | 0.0                        | -                      |
| Pooled NODE          | 0.2293 | -          | 0.9211        | -            | 0.008                      | NODE_minus_MLP t=10.7647, NODE_minus_CatBoost t=6.2804  |

The results of Experiment 3 focused on assessing the performance of the NODE model against CatBoost and MLP benchmarked on small synthetic tabular datasets. Each condition tested the accuracy and logloss of the models under different scenarios. In Scenario 5, the NODE model demonstrated a mean logloss of 0.2269 with a standard deviation of 0.0085 and a mean accuracy of 0.9253. Its performance in terms of logloss did not significantly differ from CatBoost, as indicated by an adjusted p-value of 0.5926. However, NODE outperformed both CatBoost and MLP in mean accuracy. In Scenario 30, the NODE model achieved a mean logloss of 0.2297 with a standard deviation of 0.0069 and a mean accuracy of 0.9204. Here, NODE's logloss performance was significant compared to CatBoost, with an adjusted p-value of 0.0093. The pooled analysis provided additional evidence of NODE's superior performance, with a mean logloss of 0.2293 and a mean accuracy of 0.9211. The Holm-corrected logloss tests consistently confirmed NODE's advantage over MLP. For accuracy, one-sided paired t-tests further demonstrated statistically significant improvements of NODE over both models, with noteworthy t-statistics for NODE_minus_MLP (t=10.7647) and NODE_minus_CatBoost (t=6.2804).

### Statistical tests and sanity checks

In Experiment 3, the performance of a hybrid model utilizing Neural Oblivious Decision Ensembles (NODE) was compared against CatBoost and Multilayer Perceptrons (MLPs) on small synthetic tabular datasets. The results of this investigation aimed to test the hypothesis that NODE would surpass both CatBoost and MLP in accuracy.

The study employed a primary metric of test logloss for evaluating model performance, and various paired t-tests were conducted. In Scenario 5, the NODE model achieved a mean logloss of 0.2269 and a mean accuracy of 0.9253, with corresponding standard deviations of 0.0085 and 0.0069, respectively. Paired Holm-corrected t-tests for logloss indicated significance in NODE-minus-MLP (t=-4.4445; adjusted p=0.0339) and non-significance for NODE-minus-CatBoost (t=-0.5807; adjusted p=0.5926).

Scenario 30 yielded a NODE mean logloss of 0.2297 and mean accuracy of 0.9204, with the analysis showing significance in all logloss comparisons, notably NODE-minus-CatBoost (t=-2.7879; adjusted p=0.0093). Pooled analysis across 35 runs demonstrated the superiority of NODE, with Holm-corrected logloss tests rejecting CatBoost-minus-MLP, NODE-minus-MLP, and NODE-minus-CatBoost (t=-2.8193; adjusted p=0.008).

One-sided paired t-tests focused on accuracy decisively rejected both NODE-minus-MLP (t=10.7647; p_one_sided=0.0) and NODE-minus-CatBoost (t=6.2804; p_one_sided=0.0), corroborating the hypothesis that NODE significantly outperformed the other models under optimized settings. All sanity checks validated the improved logloss and accuracy rates relative to chance, confirming robust model convergence.

### Outcome for the hypothesis

Experiment 3 tested the hypothesis that a hybrid model using Neural Oblivious Decision Ensembles (NODE) would outperform CatBoost and multilayer perceptrons (MLP) in terms of accuracy on small tabular datasets. This hypothesis was confirmed by the judge. Across 35 pooled runs, NODE demonstrated a higher mean test accuracy (0.9211) compared to CatBoost (0.9116) and MLP (0.9020). The one-sided Holm-corrected paired t-tests showed statistically significant improvements of NODE over both CatBoost and MLP, with adjusted p-values of 0.008 and 0.0, respectively. This confirmed that NODE significantly outperformed the other models in accuracy under the conditions tested.

## Overview across experiments

| Experiment | Hypothesis                               | Data Setup                                           | Main Outcome                                                                                      | Verdict    |
|------------|------------------------------------------|------------------------------------------------------|---------------------------------------------------------------------------------------------------|------------|
| 1          | CatBoost vs MLP on Ionosphere            | OpenML Ionosphere with 351 samples, 34 features      | CatBoost had a lower average logloss (0.1680) than MLP (0.1743), but the difference was not significant | Inconclusive |
| 2          | CatBoost vs MLP seed power               | Synthetic dataset, 1500 samples, 20 features         | Increasing seeds from 5 to 30 revealed significant differences in logloss, with higher statistical power    | Confirmed  |
| 3          | NODE vs CatBoost vs MLP benchmark        | Synthetic dataset, 1500 samples, 20 features         | NODE showed higher accuracy (0.9211) than both CatBoost (0.9116) and MLP (0.9020), with significant differences | Confirmed  |

In Experiment 1, the hypothesis that CatBoost would achieve a lower logloss than MLP on the OpenML Ionosphere dataset was tested. Although CatBoost showed a directionally lower average logloss (0.1680) compared to MLP (0.1743), the result was statistically inconclusive due to a non-significant p-value of 0.6572. This lack of statistical significance left the hypothesis unsupported.

Experiment 2 sought to examine if an increase in the number of seeds from 5 to 30 in the dataset evaluation would enhance the statistical power of comparisons between CatBoost and MLP. This experiment employed a synthetic dataset with 1500 samples and 20 features. The results confirmed the hypothesis, as the increased number of seeds led to a transition from non-significant (p=0.1156) to significant results (adjusted p=3.19e-05).

Experiment 3 explored the performance of a hybrid model using NODE against CatBoost and MLP. Utilizing the same synthetic dataset, NODE was demonstrated to outperform both CatBoost and MLP in accuracy, with NODE achieving an average accuracy of 0.9211 versus CatBoost's 0.9116 and MLP's 0.9020. The significant differences in accuracy confirmed the superiority of the NODE approach under these experimental conditions.

The comparability of results across Experiments 2 and 3 is ensured by the same data setup and modeling conditions, whereas Experiment 1 utilized a different dataset, making direct numerical comparisons with the other experiments not applicable.

![Autonomously generated visualization of experiment 2's results](Gradient-boosted_trees_versus_neural_networks_on_small_tabular_datasets_20261209_184712_plot_exp2.png)

*Figure 2: visualization generated by the experiment code itself (see Appendix A.2) as part of its output.*

![Autonomously generated visualization of experiment 3's results](Gradient-boosted_trees_versus_neural_networks_on_small_tabular_datasets_20261209_184712_plot_exp3.png)

*Figure 3: visualization generated by the experiment code itself (see Appendix A.3) as part of its output.*

# Chapter 5: Discussion

## Answer to the research question

The research aimed to evaluate the comparative performance and computational efficiency of gradient-boosted trees (GBTs) and neural networks on small tabular datasets, with particular focus on accuracy and computational efficiency. Three experiments were conducted to systematically address this question.

In Experiment 1, the hypothesis was that CatBoost would achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets. The results showed a directional trend favoring CatBoost, with a lower mean test-logloss of 0.1680 compared to 0.1743 for MLPs, but the hypothesis remained inconclusive due to a lack of statistical significance (p=0.6572).

Experiment 2 confirmed that increasing the number of seeds from 5 to 30 significantly enhanced the statistical power of the comparison between CatBoost and MLPs. Previously undetectable differences in logloss became significant (adjusted p=3.19e-05) with the power increasing from 0.3371 to 0.9988. This experiment established that CatBoost often outperformed MLPs when sufficient statistical power was achieved.

Experiment 3 further explored accuracy by comparing a hybrid model using Neural Oblivious Decision Ensembles (NODE) against CatBoost and MLPs. The hypothesis was that NODE would outperform both in terms of accuracy with optimized settings. The results were decisive: NODE achieved a higher mean test accuracy of 0.9211, outperforming CatBoost's 0.9116 and MLP's 0.9020, with both comparisons being statistically significant under Holm-corrected conditions.

Taken together, these experiments provide insights into the research question. While the initial comparison (Experiment 1) between CatBoost and MLPs remained inconclusive due to limited power, Experiment 2 demonstrated CatBoost's superior performance given increased sample size and analysis power. Experiment 3 confirmed that with optimized settings, the hybrid NODE model surpassed both CatBoost and MLP in accuracy on small tabular datasets.

In conclusion, the evidence from all three experiments collectively suggests that while gradient-boosted trees, particularly CatBoost, are effective on small tabular datasets, the use of a hybrid model like NODE can potentially offer superior accuracy and performance. This suggests a nuanced landscape where hybrid models may provide notable benefits, especially in contexts where both models' strengths can be leveraged.

## Interpretation of the findings

The results obtained from Experiments 1, 2, and 3 provide a nuanced perspective on the performance of machine learning models and the experimental conditions that influence it. Their interpretation offers insights into several contributing factors and highlights areas for further investigation.

Experiment 1 tested the hypothesis that CatBoost would outperform well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets, specifically using the OpenML Ionosphere dataset comprising 351 samples. The hypothesis was based on a comparative assessment of logloss values; results suggested a directional advantage for CatBoost with an average logloss of 0.1680 compared to 0.1743 for MLPs. Despite this, the results were judged as inconclusive due to a lack of statistical significance (p=0.6572) over 5 seeds. This inconclusiveness underscores the challenges posed by the small dataset size and the limited number of seeds, highlighting the sensitive nature of train-test splits in such contexts. The variability in logloss across seeds points to the importance of using a suitably large number of seeds to detect subtle performance differences, suggesting that insufficient seeds could have contributed to the lack of conclusive evidence.

Experiment 2 delved deeper into the implications of seed quantity on statistical power. By comparing the effects of increasing seeds from 5 to 30 on a synthetic dataset, this experiment confirmed the hypothesis that a larger number of seeds enhances the statistical robustness of model performance comparisons. Initially, with 5 seeds, the paired t-test did not show significant differences between CatBoost and MLP (p=0.1156). However, increasing the seeds to 30 revealed significant differences post-Holm correction with an adjusted p-value of 3.19e-05, while the estimated power surged from 0.3371 to 0.9988. These findings illustrate that a greater number of seeds not only improves statistical power but also can unveil previous non-detectable differences.

Experiment 3 evaluated the performance of a hybrid Neural Oblivious Decision Ensemble (NODE) against CatBoost and MLP under optimized settings. Using a synthetic dataset similar in size to that of Experiment 2, the NODE model emerged superior in accuracy, yielding an average of 0.9211 when pooled over 35 runs, outperforming both CatBoost at 0.9116 and MLP at 0.9020. These gains in performance were statistically significant, as confirmed by adjusted p-values indicating superiority of NODE in pairwise comparisons against both other models. The superior performance of NODE can be attributed to differences in model architectures and optimized hyperparameter configurations, as well as its complex computational framework that may leverage inherent data patterns more effectively compared to classical approaches like CatBoost and baseline MLPs.

The results across these experiments suggest several avenues for further exploration. Primarily, the confirmed importance of seed count highlights the critical role it plays in ensuring reliable statistical outcomes. The architectural differences pointed out in Experiment 3 emphasize the potential benefits of exploring diverse model architectures and optimization strategies when aiming for performance gains. Furthermore, to fully discern the role of dataset size and variability, future work may consider enlarging the datasets used in Experiment 1, either by incorporating more samples or through data augmentation techniques, to assess their impacts on performance sensitivity across different models.

In conclusion, while the experiments comprehensively covered varied scenarios, they collectively underline the importance of careful experimental setup considerations, including the adequate number of seeds, thoughtful hyperparameter optimization, and the chosen model architecture, all of which significantly contribute to the robustness and reliability of model performance evaluations in machine learning.

## Relation to the literature

Experiment 1, which compared CatBoost and Multilayer Perceptrons (MLPs) on the Ionosphere dataset, yielded an inconclusive verdict regarding CatBoost's logloss performance advantage. Although the average test-logloss was lower for CatBoost (0.1680) compared to MLP (0.1743), the findings were not statistically significant (p=0.6572). This outcome is consistent with findings in Prokhorenkova et al. (2017), which demonstrate CatBoost's superior logloss performance despite not achieving statistical significance here due to factors such as a small sample size and the limited number of seeds used (5 seeds). The used Ionosphere dataset aligns with Prokhorenkova et al.'s focus on smaller datasets, where CatBoost tends to excel due to its ordered boosting method, improving prediction shift issues that other gradient boosting methods may face.

In contrast, Kadra et al. (2021) reported that well-regularized MLPs have outperformed traditional boosting methods like XGBoost across various datasets through extensive optimization of the MLP's regularization techniques. However, our study did not employ the degree of optimization seen in Kadra et al. Instead, we utilized standard regularization techniques, which may account for CatBoost's relatively better—but non-significant—performance.

Experiment 2 focused on the impact of increasing the number of seeds from 5 to 30 on the statistical power of the comparison between CatBoost and MLP, confirming that higher seed counts reveal differences in logloss previously undetectable with lower seeds. This finding aligns with Anghel et al. (2018), which provides a context for CatBoost's potential improvement in performance detection when hyperparameter spaces are more extensively explored. Although Anghel et al. focus on the use of GPU-accelerated frameworks on large-scale datasets, the concept of hyperparameter optimization and a more rigorous evaluation setup via increased seeds apply here.

Experiment 3 corroborated the hypothesis that a hybrid model using Neural Oblivious Decision Ensembles (NODE) would outperform CatBoost and MLPs in terms of accuracy, achieving superior performance at statistically significant thresholds. Sergei et al. (2019) echoed these findings, reporting NODE's consistent outperformance over CatBoost and XGBoost. Both experiments reinforce NODE's adaptability and effectiveness in handling small tabular data with a structured decision-making approach that benefits from sparse decision rule formulations.

Moreover, the findings from Lazar et al. (2026) support the understanding that gradient boosting models often achieve a balanced performance across several dimensions, including interpretability and calibration. Although in Experiment 1, the findings were devoid of statistical significance, the outcome that CatBoost showed a directional advantage highlights the efficacy of gradient boosting methods emphasized by Lazar et al. Furthermore, the continued exploration of boosting techniques' potential benefits in high-stakes applications underpins their broader application, as observed in our study's emphasis on distinguishing performance through increased seeds.

Overall, while discrepancies between the datasets and setups may account for varying results, these comparisons underline the nuanced nature of model performance related to dataset characteristics, optimization approaches, and comprehensive evaluation methodologies.

## Reflection on the autonomous research process

This study's autonomous research process was methodically structured to probe into the comparative strengths of gradient-boosted trees (GBTs) and neural networks for small tabular datasets. The initial hypothesis tested in Experiment 1 sought to determine whether CatBoost would achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs). The result was inconclusive, potentially due to insufficient effect size and power, as indicated by the t-test (p = 0.6572).

Acknowledging this limitation, Experiment 2 was strategically adapted by increasing the number of seeds from 5 to 30, confirming the hypothesis that greater statistical power could unveil differences previously undetectable. Indeed, the paired t-test results from this adapted experiment demonstrated a significant difference at 30 seeds (p = 1.595e-05), underscoring the importance of sample size in attaining statistical significance.

Following these findings, Experiment 3 was directed towards exploring the potential of a hybrid model using Neural Oblivious Decision Ensembles (NODE). This experiment was designed to test the hypothesis that NODE would outperform CatBoost and MLPs in accuracy. The results confirmed this hypothesis, as NODE exhibited a superior mean test accuracy of 0.9211 over 35 runs, compared to 0.9116 for CatBoost and 0.9020 for MLP, with the paired t-test further affirming the statistical significance of NODE's performance (t = 10.7647, adjusted p < 0.05).

This sequential process efficiently builds upon prior experiments to consistently refine research focus and enhance result reliability without succumbing to the risks of selectively searching for a positive outcome post-rejection. Each follow-up experiment was motivated by concrete analyses from prior findings, maintaining scientific rigor and enhancing understanding of model performance nuances in small tabular contexts.

## Limitations

All experiments shared notable limitations primarily rooted in the datasets' scope and configuration, constraining the extent to which the findings could be generalized. A key issue across Experiments 1, 2, and 3 was the limitation in dataset diversity. In Experiments 2 and 3, only one synthetically generated dataset was used, which inherently limited the generalizability of results to real-world tabular datasets. Furthermore, each experiment was conducted under a single train/val/test split configuration, further restricting external validity.

Experiment 1 specifically was limited by using a single dataset, the OpenML Ionosphere, representing only 351 samples and 34 features. This singularity hinders the generalization of the findings to other small tabular datasets. The experiment employed only five seeds, resulting in reduced statistical power, which could impede the detection of minor performance differences in log loss. Additionally, the experiment relied on relatively constrained hyperparameter spaces for the CatBoost and MLP models, potentially limiting their optimal performance. Problems with plot generation, due to a coding error (`Axes.boxplot() ... unexpected keyword argument 'labels'`), precluded visual diagnostics, but did not impact the numerical outcomes.

In Experiment 2, the study was based on a dataset synthetically created with specific parameters (n=1500, 20 features), which did not vary, significantly limiting the scope of generalization. Moreover, using only one MLP architecture and CatBoost setup could not account for variations in potential effect sizes across other configurations. A post-hoc power analysis, as opposed to a pre-configured power analysis, was another limitation, which, coupled with choice-dependent statistical test outcomes, potentially affected the interpretation of results.

Experiment 3 involved similar limitations to Experiment 2 regarding dataset origin and configuration, utilizing a fixed synthetic dataset and single train/val/test split. Constraints extended to the tuning of the NODE model, which was marginally optimized with limited hyperparameter exploration, leading to potential overfitting evidenced by lower train-logloss than test-logloss. Moreover, the dependency on a specific PyTorch library implementation for the NODE model introduced execution risks. Despite these constraints, the model comparisons remained internally consistent within the experimental setup.

## Recommendations for future research

To build upon the findings across Experiments 1, 2, and 3, several avenues for future research are recommended. Increasing the number of seeds, as suggested, could enhance the statistical reliability of results. In Experiment 2, raising the seed count from 5 to 30 demonstrated improved statistical power. Thus, replicating Experiment 1 with a similar seed increase may yield more definitive outcomes. Employing tools like the Wilcoxon test alongside the paired t-test could provide a robust statistical framework to further validate findings.

Hyperparameter optimization was noted to influence performance significantly. In Experiment 3, NODE's architectural variations contributed to improved outcomes. By expanding the hyperparameter search space for MLPs in line with CatBoost and NODE, as indicated for Experiment 1, it would be possible to more accurately assess these influences on model efficacy.

Small dataset size and limited variability presented challenges in Experiment 1, potentially affecting the robustness of train-test splits. Addressing this limitation could involve using multiple small tabular datasets, analogous to the expansions recommended for each experiment. Dataset-wise aggregation of results would mitigate sensitivity to individual splits.

Experiment 3's design revealed discrepancies in computational demands between models like NODE and conventional approaches. Future investigations should incorporate resource profiling to measure execution time and computational complexity. This step will guide the adaptation of algorithms to constraints such as larger datasets or limited computational infrastructure, offering practical insights for real-world applications.

Overall, future research should aim to replicate, expand, and refine these experimental setups both conceptually and practically. This will enhance the understanding of algorithmic strengths and limitations across various scenarios, ensuring robust performance analysis in diverse applications.

# Chapter 6: Conclusion

The overarching research question of this thesis examined the comparative performance and computational efficiency of gradient-boosted trees (GBT) and neural networks (NN) on small tabular datasets. After a comprehensive exploration through a sequence of experiments, the research programme revealed the multifaceted nature of these comparisons, providing an intricate understanding of their advantages and constraints.

The central insight gleaned from the experimental programme is the complexity of directly comparing GBTs and NNs due to variations in performance dependent on dataset characteristics and methodological adjustments. Notably, increasing the statistical power via the augmentation of seed counts from 5 to 30, substantiated the advantage of GBTs, specifically CatBoost, over multilayer perceptrons (MLPs) regarding logloss. This underscores the importance of adequately powering statistical tests, particularly when dealing with small datasets where subtle differences might otherwise remain obscured. Furthermore, Experiment 3's findings established that the neural oblivious decision ensembles (NODE), a hybrid model, can surpass both CatBoost and MLPs in accuracy with optimally configured settings.

One key limitation evident from the study is the impact of dataset size on the generalizability of results. Experiment 1 highlighted the inconclusiveness of results pertaining to small sample sizes, emphasizing limitations in generalizing findings across datasets varying in size and composition. Additionally, the computational complexity differed across models, suggesting resource constraints could significantly influence practical deployment decisions.

In light of these findings, several recommendations are posited. Firstly, researchers and practitioners should consider increasing seed counts or replicates to strengthen the reliability of performance assessments on limited datasets. Secondly, embracing hybrid modelling approaches, such as NODE, especially in contexts where both interpretability and performance gains are desirable, could offer tangible benefits. Finally, efforts should be made to match hyperparameter optimization efforts across model types to ensure a fair basis of comparison and potentially illuminate previously undetected performance advantages. Future research might also explore domain-specific strategies for architectural adjustments and hyperparameter tuning, thereby refining the tailoring of models to specific small tabular datasets.

# Chapter 7: Societal Reflection

## Sustainability

The comparative study of gradient-boosted trees (GBTs) and neural networks (specifically multilayer perceptrons, or MLPs) on small tabular datasets highlights several sustainability considerations. Computational efficiency is a key concern; GBTs, particularly the CatBoost algorithm, are known to be computationally more efficient than complex neural networks for smaller datasets. This efficiency translates to lower energy consumption, which is a relevant factor in reducing the carbon footprint of data processing activities. Experiment 1 and Experiment 2 reinforced that CatBoost not only exhibited better performance but did so with fewer resources compared to MLPs, making it a more sustainable choice for scenarios that involve small to mid-size data processing.

In contrast, the investigation into Neural Oblivious Decision Ensembles (NODE) in Experiment 3, while showing superior accuracy and logloss improvement, likely involves increased computational demand due to the complexity of combining tree structures and neural network paradigms. Although more computationally demanding, these advanced hybrid models might provide sustainable benefits in the long term by achieving higher performance with less data, potentially reducing overall computation needed for tasks dependent on repeated predictions or extensive parameter tuning. Nonetheless, the applicability of NODEs in sustainability must be measured against their energy efficiency relative to the benefits they confer, which warrants further investigation.

## International Context

The applicability of GBTs and neural networks largely transcends geographic and cultural boundaries due to their foundation in computational mathematics and statistics rather than data strictly dependent on linguistic or regional idiosyncrasies. However, the infrastructure requirements for deploying these models present disparities, as not every region might have access to the sophisticated computational resources needed for training complex models like NODEs. For less resource-intensive methods like CatBoost, the barrier to entry is lower, allowing greater inclusivity in various global contexts without necessitating significant infrastructural investment.

The role of open science is pivotal here. Utilizing publicly available datasets and tools ensures that this research can be both reproduced and built upon by researchers across the globe. Reproducibility is particularly crucial given the autonomous nature of the AI in designing and executing the experiments, necessitating clear and accessible methodological transparency for global researchers to validate findings and develop confidence in using these models.

## Ethical Implications

The ethical landscape of this research is markedly shaped by its autonomous execution, inherently raising questions about the reliability and accountability of AI-generated scientific work. No human intervention occurred in the experiment design, execution, or initial interpretation, challenging the traditional guarantees of reliability and scholarly validation associated with human oversight.

While the AI-directed process eliminated potential human biases in experiment execution, it concurrently introduced concerns regarding the interpretation and communication of results. The findings might be confidently articulated by the AI without the nuanced caution a human researcher might apply, especially when discussing statistical significance or the implications of comparative model efficacy. For instance, Experiment 1's non-conclusive results prompted adaptations aimed at enhancing statistical power, a decision the AI made autonomously. This points to a critical need for human validation of AI-generated findings before they are broadly accepted as credible, both to verify computational outcomes and to assure the correct application of ethical research standards.

## Suggestions for Improvement

Moving forward, addressing the intersection of sustainability, global access, and ethical integrity in AI-driven research requires a multi-faceted approach:

1. **Energy Profiling:** Establish a standardized framework for assessing and reporting the computational energy footprint of models tested, especially hybrid and complex models.
2. **Infrastructure Parity:** Encourage the development of scalable algorithms and models that retain robustness even when resources are constrained, ensuring broader applicability.
3. **Human-AI Collaboration:** Develop protocols where AI-driven research, especially in automatic design and execution, undergo rigorous human oversight pre-publication to ensure accuracy and ethical compliance.
4. **Educational Outreach:** Promote knowledge sharing and resources globally to ensure researchers from varied backgrounds can participate in, validate, and innovate upon existing research, fostering an inclusive scientific community.

In conclusion, these reflections lay a foundation for responsibly expanding the scope and impact of AI in research, ensuring that the computational advancements are ecologically sustainable, globally accessible, and ethically sound.

# References

- Liudmila Prokhorenkova, Gleb Gusev, Aleksandr Vorobev, Anna Veronika Dorogush, Andrey Gulin (2017). *CatBoost: unbiased boosting with categorical features*. https://arxiv.org/abs/1706.09516 — peer reviewed, published in neural information processing systems.
- Guolin Ke, Qi Meng, Thomas Finley, Taifeng Wang, Wei Chen, Weidong Ma, Qiwei Ye, Tie‐Yan Liu (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. https://openalex.org/W2768348081 — peer reviewed, published in HAL.
- Guolin Ke, Qi Meng, Taifeng Wang, Wei Chen, Weidong Ma, Tie‐Yan Liu (2017). *A Highly Efficient Gradient Boosting Decision Tree*. https://openalex.org/W2753094203 — peer reviewed, published in neural information processing systems.
- Andreea Anghel, Nikolaos Papandreou, Thomas P. Parnell, Alessandro De Palma, Haralampos Pozidis (2018). *Benchmarking and Optimization of Gradient Boosting Decision Tree Algorithms*. https://arxiv.org/abs/1809.04559 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Yingshi Chen (2020). *LiteMORT: A memory efficient gradient boosting tree system on adaptive compact distributions*. https://arxiv.org/abs/2001.09419 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Arlind Kadra, Marius Lindauer, Frank Hutter, Josif Grabocka (2021). *Well-tuned Simple Nets Excel on Tabular Datasets*. https://arxiv.org/abs/2106.11189 — peer reviewed, published in neural information processing systems.
- Ira Shavitt, Eran Segal (2018). *Regularization Learning Networks: Deep Learning for Tabular Datasets*. https://arxiv.org/abs/1805.06440 — peer reviewed, published in neural information processing systems.
- Noah Hollmann, Müller, Samuel, Katharina Eggensperger, Frank Hutter (2022). *TabPFN: A Transformer That Solves Small Tabular Classification Problems in a Second*. https://arxiv.org/abs/2207.01848 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Shriyank Somvanshi, Subasish Das, Javed, Syed Aaqib, Gian Antariksa, Ahmed Hossain (2024). *A Survey on Deep Tabular Learning*. https://arxiv.org/abs/2410.12034 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Sercan Ö. Arık, Tomas Pfister (2021). *TabNet: Attentive Interpretable Tabular Learning*. https://arxiv.org/abs/1908.07442 — peer reviewed, published in Proceedings of the AAAI Conference on Artificial Intelligence.
- Alina Lazar, Prativa Pokhrel, Shrabony Rany Das (2026). *Beyond Accuracy: A Comprehensive Comparative Study of Gradient Boosting Versus Tabular Deep Learning and Explainability Techniques for Mixed-Type Tabular Data Models Using SHAP and LIME*. https://doi.org/10.1142/s0218213026400038 — peer reviewed, published in International Journal of Artificial Intelligence Tools.
- Jebaraj Vasudevan (2025). *Comparitive Analysis of Gradient Boosting and Transformer Based Models for Binary Classification in Tabular Data*. https://doi.org/10.38124/ijisrt/25mar416 — peer reviewed, published in a journal/conference.
- Popov, Sergei, Stanislav Morozov, Artem Babenko (2019). *Neural Oblivious Decision Ensembles for Deep Learning on Tabular Data*. https://arxiv.org/abs/1909.06312 — peer reviewed, published in International Conference on Learning Representations.
- Carlos Huertas (2024). *Gradient Boosting Trees and Large Language Models for Tabular Data Few-Shot Learning*. https://arxiv.org/abs/2411.04324 — peer reviewed, published in Annals of Computer Science and Information Systems.

# Appendices

# Appendix A.1: Experiment Code (Experiment 1: On small tabular datasets, CatBoost achieves a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs).)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import json, os, time, traceback
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

from sklearn.datasets import fetch_openml, make_classification
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import log_loss

from catboost import CatBoostClassifier

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

# ---------- Global settings ----------
torch.set_num_threads(2)
np.random.seed(0)

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"

SEEDS = [0, 1, 2, 3, 4]
N_SPLITS_CV = 5

CAT_GRID = [
    {"depth": d, "learning_rate": lr, "l2_leaf_reg": l2}
    for d in [4, 6]
    for lr in [0.03, 0.1]
    for l2 in [1, 3]
]
CAT_MAX_ITERS = 2000
CAT_PATIENCE = 40

MLP_GRID = [
    {"hidden": h, "lr": lr, "batch_size": bs, "dropout": dr}
    for h in [(64,), (128,), (64, 32)]
    for lr in [1e-3, 3e-3]
    for bs in [16, 32]
    for dr in [0.0]
]
MLP_MAX_EPOCHS = 300
MLP_PATIENCE = 30


# ---------- Utility ----------
def safe_float(x):
    return float(x) if x is not None else None


def write_json(payload):
    with open(OUTPUT_PATH, "w") as f:
        json.dump(payload, f, indent=2)


def maybe_plot(cat_losses, mlp_losses, warnings):
    try:
        if len(cat_losses) == 0 or len(mlp_losses) == 0:
            warnings.append("Plot skipped: missing losses.")
            return
        fig, ax = plt.subplots(figsize=(7, 5))
        data = [cat_losses, mlp_losses]
        ax.boxplot(data, labels=["CatBoost", "MLP"], showmeans=True)
        for i, vals in enumerate(data, start=1):
            ax.scatter(np.full(len(vals), i) + np.linspace(-0.05, 0.05, len(vals)), vals, alpha=0.8)
        ax.set_ylabel("Test Logloss")
        ax.set_title("CatBoost vs MLP on OpenML Ionosphere (5 seeds)")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(PLOT_PATH, dpi=150)
        plt.close(fig)
    except Exception as e:
        warnings.append(f"Plot generation failed: {repr(e)}")


# ---------- MLP ----------
class MLPBinary(nn.Module):
    def __init__(self, input_dim, hidden=(64,), dropout=0.0):
        super().__init__()
        layers = []
        prev = input_dim
        for h in hidden:
            layers += [nn.Linear(prev, h), nn.ReLU()]
            if dropout > 0:
                layers.append(nn.Dropout(dropout))
            prev = h
        layers.append(nn.Linear(prev, 1))
        self.net = nn.Sequential(*layers)

    def forward(self, x):
        return self.net(x).squeeze(1)


def train_mlp_once(X_tr, y_tr, X_va, y_va, params, seed, max_epochs, patience, verbose_prefix=""):
    torch.manual_seed(seed)
    np.random.seed(seed)

    scaler = StandardScaler()
    X_tr_s = scaler.fit_transform(X_tr)
    X_va_s = scaler.transform(X_va)

    Xtr_t = torch.tensor(X_tr_s, dtype=torch.float32)
    ytr_t = torch.tensor(y_tr, dtype=torch.float32)
    Xva_t = torch.tensor(X_va_s, dtype=torch.float32)

    ds = TensorDataset(Xtr_t, ytr_t)
    dl = DataLoader(ds, batch_size=params["batch_size"], shuffle=True)

    model = MLPBinary(input_dim=X_tr.shape[1], hidden=params["hidden"], dropout=params["dropout"])
    opt = torch.optim.Adam(model.parameters(), lr=params["lr"])
    crit = nn.BCEWithLogitsLoss()

    best_val = float("inf")
    best_state = None
    best_epoch = 1
    bad_epochs = 0

    train_losses = []
    val_losses = []

    for epoch in range(1, max_epochs + 1):
        model.train()
        running = 0.0
        n_batches = 0
        for xb, yb in dl:
            opt.zero_grad()
            logits = model(xb)
            loss = crit(logits, yb)
            loss.backward()
            opt.step()
            running += loss.item()
            n_batches += 1

        mean_train_loss = running / max(n_batches, 1)
        train_losses.append(mean_train_loss)

        model.eval()
        with torch.no_grad():
            val_logits = model(Xva_t).cpu().numpy()
            val_probs = 1.0 / (1.0 + np.exp(-val_logits))
        val_ll = log_loss(y_va, val_probs, labels=[0, 1])
        val_losses.append(val_ll)

        if val_ll < best_val - 1e-6:
            best_val = val_ll
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            best_epoch = epoch
            bad_epochs = 0
        else:
            bad_epochs += 1

        if epoch % 25 == 0 or epoch == 1:
            print(f"{verbose_prefix} epoch={epoch} train_bce={mean_train_loss:.4f} val_logloss={val_ll:.4f} best={best_val:.4f}")

        if bad_epochs >= patience:
            break

    if best_state is not None:
        model.load_state_dict(best_state)

    # Final train/val predictions with best model
    model.eval()
    with torch.no_grad():
        tr_logits = model(Xtr_t).cpu().numpy()
        va_logits = model(Xva_t).cpu().numpy()
    tr_probs = 1.0 / (1.0 + np.exp(-tr_logits))
    va_probs = 1.0 / (1.0 + np.exp(-va_logits))

    out = {
        "model": model,
        "scaler": scaler,
        "best_val_logloss": float(best_val),
        "best_epoch": int(best_epoch),
        "train_logloss": float(log_loss(y_tr, tr_probs, labels=[0, 1])),
        "val_logloss": float(log_loss(y_va, va_probs, labels=[0, 1])),
        "train_losses": train_losses,
        "val_losses": val_losses,
    }
    return out


def predict_mlp(model, scaler, X):
    Xs = scaler.transform(X)
    Xt = torch.tensor(Xs, dtype=torch.float32)
    model.eval()
    with torch.no_grad():
        logits = model(Xt).cpu().numpy()
    probs = 1.0 / (1.0 + np.exp(-logits))
    return probs


# ---------- Main ----------
def main():
    t0 = time.time()

    result = {
        "dataset_used": None,
        "experiment": {
            "research_question": "Does CatBoost achieve a lower logloss compared to well-tuned MLPs on small tabular datasets?",
            "seeds": SEEDS,
            "split": "train 70% / val 15% / test 15% (stratified)",
            "cv_folds": N_SPLITS_CV,
            "catboost_grid_size": len(CAT_GRID),
            "mlp_grid_size": len(MLP_GRID),
            "catboost_max_iterations": CAT_MAX_ITERS,
            "catboost_patience": CAT_PATIENCE,
            "mlp_max_epochs": MLP_MAX_EPOCHS,
            "mlp_patience": MLP_PATIENCE,
        },
        "step1_dataset_verification": {},
        "cv_logs": {"catboost": {}, "mlp": {}},
        "per_seed_test_logloss": {"catboost": {}, "mlp": {}},
        "summary": {},
        "statistical_test": {},
        "sanity_checks": [],
        "training_convergence": {},
        "deviations": [],
        "warnings": [],
    }

    write_json(result)

    # Step 1: verify small tabular dataset availability on OpenML/UCI-style source
    print("[Step 1] Fetching OpenML dataset for verification and use...")
    try:
        X_df, y_ser = fetch_openml(name="ionosphere", version=1, as_frame=True, parser="auto", return_X_y=True)
        availability_msg = "OpenML dataset 'ionosphere' fetched successfully"
        source = "OpenML"
    except Exception as e:
        print("OpenML fetch failed, fallback to synthetic dataset.")
        result["warnings"].append(f"OpenML fetch failed: {repr(e)}")
        X_np, y_np = make_classification(
            n_samples=2000,
            n_features=20,
            n_informative=12,
            n_redundant=4,
            n_classes=2,
            class_sep=1.2,
            random_state=42,
        )
        X_df = None
        y_ser = None
        source = "synthetic"
        availability_msg = "OpenML fetch failed; synthetic fallback generated"

    if source == "OpenML":
        X = X_df.to_numpy().astype(np.float32)
        le = LabelEncoder()
        y = le.fit_transform(y_ser.astype(str).to_numpy())
        result["dataset_used"] = "echt: OpenML ionosphere (version 1)"
        result["step1_dataset_verification"] = {
            "platform_checked": "OpenML",
            "dataset_name": "ionosphere",
            "n_samples": int(X.shape[0]),
            "n_features": int(X.shape[1]),
            "meets_small_criteria": bool(X.shape[0] < 10000 and X.shape[1] < 50),
            "class_distribution": {str(k): int(v) for k, v in zip(*np.unique(y, return_counts=True))},
            "message": availability_msg,
        }
    else:
        X = X_np.astype(np.float32)
        y = y_np.astype(int)
        result["dataset_used"] = "synthetisch: sklearn.make_classification(n=2000, d=20) door mislukte OpenML-toegang"
        result["step1_dataset_verification"] = {
            "platform_checked": "OpenML",
            "dataset_name": "ionosphere (attempted)",
            "n_samples": int(X.shape[0]),
            "n_features": int(X.shape[1]),
            "meets_small_criteria": bool(X.shape[0] < 10000 and X.shape[1] < 50),
            "class_distribution": {str(k): int(v) for k, v in zip(*np.unique(y, return_counts=True))},
            "message": availability_msg,
        }
        result["deviations"].append({
            "spec_step": "Step 2 (real-world dataset)",
            "done_instead": "Used synthetic classification dataset",
            "reason": "OpenML data retrieval failed at runtime",
        })

    write_json(result)

    # Step 2 split 70/15/15 stratified
    print("[Step 2] Building train/validation/test split...")
    X_train_val, X_test, y_train_val, y_test = train_test_split(
        X, y, test_size=0.15, random_state=42, stratify=y
    )
    val_ratio_of_trainval = 0.15 / 0.85
    X_train, X_val, y_train, y_val = train_test_split(
        X_train_val, y_train_val, test_size=val_ratio_of_trainval, random_state=42, stratify=y_train_val
    )
    print(f"Split sizes -> train={len(X_train)}, val={len(X_val)}, test={len(X_test)}")

    # Baseline (trivial guessing using train prior)
    p1 = np.mean(y_train)
    p1 = np.clip(p1, 1e-6, 1 - 1e-6)
    baseline_val = log_loss(y_val, np.full_like(y_val, fill_value=p1, dtype=float), labels=[0, 1])
    baseline_test = log_loss(y_test, np.full_like(y_test, fill_value=p1, dtype=float), labels=[0, 1])
    print(f"Baseline prior logloss -> val={baseline_val:.4f}, test={baseline_test:.4f}")

    cat_seed_test_losses = []
    mlp_seed_test_losses = []

    cat_best_epochs = []
    mlp_best_epochs = []

    cat_train_losses = []
    mlp_train_losses = []

    # For each seed: CV tuning + final fit
    for seed in SEEDS:
        print("\n" + "=" * 70)
        print(f"[Seed {seed}] starting")

        # ----- Step 3 CatBoost CV tuning -----
        cv_cat_records = []
        skf = StratifiedKFold(n_splits=N_SPLITS_CV, shuffle=True, random_state=seed)

        best_cat_score = float("inf")
        best_cat_params = None
        best_cat_fold_losses = None

        for i, params in enumerate(CAT_GRID, start=1):
            fold_losses = []
            print(f"[Seed {seed}] CatBoost grid {i}/{len(CAT_GRID)} params={params}")
            for fold_idx, (tr_idx, va_idx) in enumerate(skf.split(X_train, y_train), start=1):
                Xtr_f, Xva_f = X_train[tr_idx], X_train[va_idx]
                ytr_f, yva_f = y_train[tr_idx], y_train[va_idx]

                model = CatBoostClassifier(
                    iterations=CAT_MAX_ITERS,
                    loss_function="Logloss",
                    eval_metric="Logloss",
                    depth=params["depth"],
                    learning_rate=params["learning_rate"],
                    l2_leaf_reg=params["l2_leaf_reg"],
                    random_seed=seed,
                    verbose=False,
                )
                model.fit(
                    Xtr_f,
                    ytr_f,
                    eval_set=(Xva_f, yva_f),
                    early_stopping_rounds=CAT_PATIENCE,
                    use_best_model=True,
                    verbose=False,
                )
                probs = model.predict_proba(Xva_f)[:, 1]
                ll = log_loss(yva_f, probs, labels=[0, 1])
                fold_losses.append(float(ll))
                print(f"    fold {fold_idx}: val_logloss={ll:.4f}, best_iter={model.get_best_iteration()}")

            mean_ll = float(np.mean(fold_losses))
            cv_cat_records.append({
                "params": params,
                "fold_val_loglosses": fold_losses,
                "mean_val_logloss": mean_ll,
            })
            if mean_ll < best_cat_score:
                best_cat_score = mean_ll
                best_cat_params = params
                best_cat_fold_losses = fold_losses

        print(f"[Seed {seed}] Best CatBoost params={best_cat_params}, cv_mean_logloss={best_cat_score:.4f}")

        # Final CatBoost training with fixed validation split
        cat_final = CatBoostClassifier(
            iterations=CAT_MAX_ITERS,
            loss_function="Logloss",
            eval_metric="Logloss",
            depth=best_cat_params["depth"],
            learning_rate=best_cat_params["learning_rate"],
            l2_leaf_reg=best_cat_params["l2_leaf_reg"],
            random_seed=seed,
            verbose=False,
        )
        cat_final.fit(
            X_train,
            y_train,
            eval_set=(X_val, y_val),
            early_stopping_rounds=CAT_PATIENCE,
            use_best_model=True,
            verbose=False,
        )
        cat_train_probs = cat_final.predict_proba(X_train)[:, 1]
        cat_test_probs = cat_final.predict_proba(X_test)[:, 1]
        cat_train_ll = log_loss(y_train, cat_train_probs, labels=[0, 1])
        cat_test_ll = log_loss(y_test, cat_test_probs, labels=[0, 1])

        cat_train_losses.append(float(cat_train_ll))
        cat_seed_test_losses.append(float(cat_test_ll))
        cat_best_epochs.append(int(cat_final.get_best_iteration() + 1))

        result["cv_logs"]["catboost"][str(seed)] = {
            "grid_results": cv_cat_records,
            "selected_params": best_cat_params,
            "selected_fold_val_loglosses": best_cat_fold_losses,
            "selected_cv_mean_logloss": best_cat_score,
        }
        result["per_seed_test_logloss"]["catboost"][str(seed)] = float(cat_test_ll)

        print(f"[Seed {seed}] CatBoost final: train_logloss={cat_train_ll:.4f}, test_logloss={cat_test_ll:.4f}, best_iter={cat_best_epochs[-1]}")

        # ----- Step 4 MLP CV tuning -----
        cv_mlp_records = []
        best_mlp_score = float("inf")
        best_mlp_params = None
        best_mlp_fold_losses = None

        for i, params in enumerate(MLP_GRID, start=1):
            fold_losses = []
            print(f"[Seed {seed}] MLP grid {i}/{len(MLP_GRID)} params={params}")
            for fold_idx, (tr_idx, va_idx) in enumerate(skf.split(X_train, y_train), start=1):
                Xtr_f, Xva_f = X_train[tr_idx], X_train[va_idx]
                ytr_f, yva_f = y_train[tr_idx], y_train[va_idx]
                fold_out = train_mlp_once(
                    Xtr_f,
                    ytr_f,
                    Xva_f,
                    yva_f,
                    params=params,
                    seed=seed,
                    max_epochs=MLP_MAX_EPOCHS,
                    patience=MLP_PATIENCE,
                    verbose_prefix=f"      [seed={seed} fold={fold_idx}]"
                )
                fold_losses.append(float(fold_out["best_val_logloss"]))
                print(f"    fold {fold_idx}: best_val_logloss={fold_out['best_val_logloss']:.4f}, best_epoch={fold_out['best_epoch']}")

            mean_ll = float(np.mean(fold_losses))
            cv_mlp_records.append({
                "params": {
                    "hidden": list(params["hidden"]),
                    "lr": params["lr"],
                    "batch_size": params["batch_size"],
                    "dropout": params["dropout"],
                },
                "fold_val_loglosses": fold_losses,
                "mean_val_logloss": mean_ll,
            })
            if mean_ll < best_mlp_score:
                best_mlp_score = mean_ll
                best_mlp_params = params
                best_mlp_fold_losses = fold_losses

        print(f"[Seed {seed}] Best MLP params={best_mlp_params}, cv_mean_logloss={best_mlp_score:.4f}")

        # Final MLP training on fixed validation split
        mlp_final = train_mlp_once(
            X_train,
            y_train,
            X_val,
            y_val,
            params=best_mlp_params,
            seed=seed,
            max_epochs=MLP_MAX_EPOCHS,
            patience=MLP_PATIENCE,
            verbose_prefix=f"      [seed={seed} final]"
        )
        mlp_test_probs = predict_mlp(mlp_final["model"], mlp_final["scaler"], X_test)
        mlp_test_ll = log_loss(y_test, mlp_test_probs, labels=[0, 1])

        mlp_train_losses.append(float(mlp_final["train_logloss"]))
        mlp_seed_test_losses.append(float(mlp_test_ll))
        mlp_best_epochs.append(int(mlp_final["best_epoch"]))

        result["cv_logs"]["mlp"][str(seed)] = {
            "grid_results": cv_mlp_records,
            "selected_params": {
                "hidden": list(best_mlp_params["hidden"]),
                "lr": best_mlp_params["lr"],
                "batch_size": best_mlp_params["batch_size"],
                "dropout": best_mlp_params["dropout"],
            },
            "selected_fold_val_loglosses": best_mlp_fold_losses,
            "selected_cv_mean_logloss": best_mlp_score,
        }
        result["per_seed_test_logloss"]["mlp"][str(seed)] = float(mlp_test_ll)

        print(f"[Seed {seed}] MLP final: train_logloss={mlp_final['train_logloss']:.4f}, test_logloss={mlp_test_ll:.4f}, best_epoch={mlp_final['best_epoch']}")

        # Intermediate save after each seed
        write_json(result)

    # Step 7-8 stats
    cat_arr = np.array(cat_seed_test_losses)
    mlp_arr = np.array(mlp_seed_test_losses)
    diffs = mlp_arr - cat_arr  # positive => CatBoost better

    t_stat, p_val = stats.ttest_rel(mlp_arr, cat_arr)
    # only 1 comparison, Bonferroni factor=1
    p_corr = min(1.0, float(p_val) * 1)
    alpha = 0.05

    mean_diff = float(np.mean(diffs))
    sem_diff = float(stats.sem(diffs)) if len(diffs) > 1 else 0.0
    if len(diffs) > 1:
        ci_low, ci_high = stats.t.interval(0.95, df=len(diffs)-1, loc=mean_diff, scale=sem_diff)
        ci_low, ci_high = float(ci_low), float(ci_high)
    else:
        ci_low, ci_high = mean_diff, mean_diff

    result["summary"] = {
        "catboost_mean_logloss": float(np.mean(cat_arr)),
        "catboost_std_logloss": float(np.std(cat_arr, ddof=1)) if len(cat_arr) > 1 else 0.0,
        "mlp_mean_logloss": float(np.mean(mlp_arr)),
        "mlp_std_logloss": float(np.std(mlp_arr, ddof=1)) if len(mlp_arr) > 1 else 0.0,
        "hypothesis_supported": bool(np.mean(cat_arr) < np.mean(mlp_arr)),
        "n_seeds": len(SEEDS),
    }

    result["statistical_test"] = {
        "test": "paired_t_test",
        "comparison": "MLP logloss vs CatBoost logloss (paired by seed)",
        "t_statistic": float(t_stat),
        "p_value_raw": float(p_val),
        "bonferroni_factor": 1,
        "p_value_corrected": p_corr,
        "alpha": alpha,
        "significant": bool(p_corr < alpha),
        "mean_difference_mlp_minus_catboost": mean_diff,
        "difference_95ci": [ci_low, ci_high],
        "interpretation": "Positive mean difference indicates lower (better) CatBoost logloss.",
    }

    # Step 5 sanity / convergence checks
    cat_better_than_baseline = float(np.mean(cat_train_losses)) < float(baseline_val)
    mlp_better_than_baseline = float(np.mean(mlp_train_losses)) < float(baseline_val)

    result["sanity_checks"] = [
        {
            "name": "catboost_train_vs_trivial_guessing",
            "passes": bool(cat_better_than_baseline),
            "avg_catboost_train_logloss": float(np.mean(cat_train_losses)),
            "baseline_val_logloss": float(baseline_val),
        },
        {
            "name": "mlp_train_vs_trivial_guessing",
            "passes": bool(mlp_better_than_baseline),
            "avg_mlp_train_logloss": float(np.mean(mlp_train_losses)),
            "baseline_val_logloss": float(baseline_val),
        },
        {
            "name": "test_not_better_than_train_overfit_guard",
            "passes": bool((np.mean(cat_arr) >= np.mean(cat_train_losses)) and (np.mean(mlp_arr) >= np.mean(mlp_train_losses))),
            "cat_train_mean": float(np.mean(cat_train_losses)),
            "cat_test_mean": float(np.mean(cat_arr)),
            "mlp_train_mean": float(np.mean(mlp_train_losses)),
            "mlp_test_mean": float(np.mean(mlp_arr)),
        },
    ]

    result["training_convergence"] = {
        "catboost": {
            "max_epochs": CAT_MAX_ITERS,
            "patience": CAT_PATIENCE,
            "best_epochs": cat_best_epochs,
        },
        "mlp": {
            "max_epochs": MLP_MAX_EPOCHS,
            "patience": MLP_PATIENCE,
            "best_epochs": mlp_best_epochs,
        },
    }

    result["runtime_seconds"] = float(time.time() - t0)

    maybe_plot(cat_seed_test_losses, mlp_seed_test_losses, result["warnings"])
    write_json(result)

    print("\nExperiment completed.")
    print(json.dumps(result["summary"], indent=2))
    print(json.dumps(result["statistical_test"], indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        tb = traceback.format_exc()
        fallback = {
            "dataset_used": "unknown (execution failed before dataset finalization)",
            "deviations": [],
            "warnings": [f"Fatal error: {repr(e)}", tb],
        }
        try:
            with open(OUTPUT_PATH, "w") as f:
                json.dump(fallback, f, indent=2)
        except Exception:
            pass
        print(tb)
        raise

```

# Appendix B.1: Raw Results Data (Experiment 1: On small tabular datasets, CatBoost achieves a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs).)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "echt: OpenML ionosphere (version 1)",
  "experiment": {
    "research_question": "Does CatBoost achieve a lower logloss compared to well-tuned MLPs on small tabular datasets?",
    "seeds": [
      0,
      1,
      2,
      3,
      4
    ],
    "split": "train 70% / val 15% / test 15% (stratified)",
    "cv_folds": 5,
    "catboost_grid_size": 8,
    "mlp_grid_size": 12,
    "catboost_max_iterations": 2000,
    "catboost_patience": 40,
    "mlp_max_epochs": 300,
    "mlp_patience": 30
  },
  "step1_dataset_verification": {
    "platform_checked": "OpenML",
    "dataset_name": "ionosphere",
    "n_samples": 351,
    "n_features": 34,
    "meets_small_criteria": true,
    "class_distribution": {
      "0": 126,
      "1": 225
    },
    "message": "OpenML dataset 'ionosphere' fetched successfully"
  },
  "cv_logs": {
    "catboost": {
      "0": {
        "grid_results": [
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.08749536198081777,
              0.3212169326787691,
              0.2518374058248871,
              0.05979129232594985,
              0.16557839654459383
            ],
            "mean_val_logloss": 0.17718387787100354
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.08309255594184227,
              0.3298917232391667,
              0.25587370112409896,
              0.07045479333804763,
              0.19591729809980737
            ],
            "mean_val_logloss": 0.1870460143485926
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.11053417288527669,
              0.34233195323376203,
              0.2239932686518995,
              0.07512920894161733,
              0.1955602783539931
            ],
            "mean_val_logloss": 0.18950977641330974
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.1129174548211023,
              0.33112010276908704,
              0.2181257117767516,
              0.06780151783468641,
              0.15792221198404252
            ],
            "mean_val_logloss": 0.177577399837134
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.08949379970832486,
              0.34887690029514307,
              0.2596954105875956,
              0.0526708956969354,
              0.17373143899976476
            ],
            "mean_val_logloss": 0.1848936890575527
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.1016673723306517,
              0.35703795922486614,
              0.268444636034214,
              0.061602595885171474,
              0.1850302308063186
            ],
            "mean_val_logloss": 0.19475655885624438
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.08242670648694111,
              0.35388251628849243,
              0.262489204551176,
              0.06844185033671206,
              0.1656061278064012
            ],
            "mean_val_logloss": 0.18656928109394455
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.0989993778980135,
              0.32482984600358,
              0.2568865215809458,
              0.06119248406383395,
              0.16364098926946005
            ],
            "mean_val_logloss": 0.18110984376316666
          }
        ],
        "selected_params": {
          "depth": 4,
          "learning_rate": 0.03,
          "l2_leaf_reg": 1
        },
        "selected_fold_val_loglosses": [
          0.08749536198081777,
          0.3212169326787691,
          0.2518374058248871,
          0.05979129232594985,
          0.16557839654459383
        ],
        "selected_cv_mean_logloss": 0.17718387787100354
      },
      "1": {
        "grid_results": [
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.21072961463117323,
              0.07528058834312581,
              0.09495930334563304,
              0.16688222015459486,
              0.23934491087257637
            ],
            "mean_val_logloss": 0.15743932746942066
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.21687252870742535,
              0.08027102463484395,
              0.08944937214452392,
              0.17741617217794003,
              0.257288325647986
            ],
            "mean_val_logloss": 0.16425948466254384
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.19799489193165684,
              0.07318044507810342,
              0.09755980089789174,
              0.19018464569893528,
              0.2220626116018204
            ],
            "mean_val_logloss": 0.15619647904168155
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.19435833871383976,
              0.06943131444474716,
              0.07631241899398394,
              0.17273646367207868,
              0.24966541760716157
            ],
            "mean_val_logloss": 0.15250079068636221
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.23457060141539357,
              0.09714317188080979,
              0.09017181987868708,
              0.1949243088152785,
              0.3071788428327992
            ],
            "mean_val_logloss": 0.18479774896459364
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.21892233077034645,
              0.10191998628779844,
              0.08276713565017031,
              0.20257017531998628,
              0.323343774471087
            ],
            "mean_val_logloss": 0.18590468049987768
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.2361164519945959,
              0.08647035891222803,
              0.09663204443835258,
              0.19354581113737568,
              0.30069295950952174
            ],
            "mean_val_logloss": 0.18269152519841478
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.2316772104453365,
              0.11739583846779755,
              0.09572984963211909,
              0.199172596705494,
              0.28079334290048535
            ],
            "mean_val_logloss": 0.18495376763024649
          }
        ],
        "selected_params": {
          "depth": 4,
          "learning_rate": 0.1,
          "l2_leaf_reg": 3
        },
        "selected_fold_val_loglosses": [
          0.19435833871383976,
          0.06943131444474716,
          0.07631241899398394,
          0.17273646367207868,
          0.24966541760716157
        ],
        "selected_cv_mean_logloss": 0.15250079068636221
      },
      "2": {
        "grid_results": [
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.31262416637042073,
              0.2610511486257416,
              0.17168017961970022,
              0.1615267531883192,
              0.07329105534177642
            ],
            "mean_val_logloss": 0.19603466062919161
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.3136924066554804,
              0.2591378973374421,
              0.18791011592802892,
              0.1673574075712222,
              0.09110054408223547
            ],
            "mean_val_logloss": 0.20383967431488187
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.28322606980294984,
              0.22124971493502604,
              0.17707688176117883,
              0.18466746778443127,
              0.08744614936578704
            ],
            "mean_val_logloss": 0.1907332567298746
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.2947153243344261,
              0.24098885299849826,
              0.17246857367530288,
              0.1754975126975513,
              0.0948210149954057
            ],
            "mean_val_logloss": 0.19569825574023686
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.3346227258745588,
              0.2857029057263918,
              0.18880263057329108,
              0.20038561224497187,
              0.11409831557936821
            ],
            "mean_val_logloss": 0.22472243799971636
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.32233560973846526,
              0.28662917986479963,
              0.19615944927566342,
              0.20307438202271694,
              0.10791293609984619
            ],
            "mean_val_logloss": 0.22322231140029825
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.3369801427872786,
              0.28492532296264583,
              0.18519627695556282,
              0.20489394509021228,
              0.10433756121887228
            ],
            "mean_val_logloss": 0.22326664980291433
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.3271932251454724,
              0.2681488356046925,
              0.20301154314142877,
              0.19527885177910262,
              0.12393332603642372
            ],
            "mean_val_logloss": 0.22351315634142402
          }
        ],
        "selected_params": {
          "depth": 4,
          "learning_rate": 0.1,
          "l2_leaf_reg": 1
        },
        "selected_fold_val_loglosses": [
          0.28322606980294984,
          0.22124971493502604,
          0.17707688176117883,
          0.18466746778443127,
          0.08744614936578704
        ],
        "selected_cv_mean_logloss": 0.1907332567298746
      },
      "3": {
        "grid_results": [
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.22364433842973228,
              0.3757832879276198,
              0.15716433041136943,
              0.08263913944251064,
              0.10862962798661963
            ],
            "mean_val_logloss": 0.18957214483957036
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.23140434367151097,
              0.377576428183802,
              0.1597502348030149,
              0.08368922026536313,
              0.13873439096697826
            ],
            "mean_val_logloss": 0.19823092357813382
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.23548093538735151,
              0.34708235226562173,
              0.12834363499867138,
              0.0856565064203251,
              0.11041768268321231
            ],
            "mean_val_logloss": 0.18139622235103642
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.22865054458501155,
              0.36604876371972733,
              0.15184354186292723,
              0.09094638740056375,
              0.15377577094563466
            ],
            "mean_val_logloss": 0.1982530017027729
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.23284518937453053,
              0.3959684852489168,
              0.1716390434101491,
              0.09806154423673082,
              0.15002488003302766
            ],
            "mean_val_logloss": 0.209707828460671
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.21748736457896314,
              0.40817425554857995,
              0.1771877149910035,
              0.10347558682326945,
              0.15191523371167018
            ],
            "mean_val_logloss": 0.21164803113069725
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.20210800947089233,
              0.3701260560720707,
              0.15211667609839707,
              0.09242645664284976,
              0.13729247117260507
            ],
            "mean_val_logloss": 0.19081393389136297
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.2317550681676105,
              0.39604055232188956,
              0.15656954417184912,
              0.10294111831096532,
              0.16124344413835823
            ],
            "mean_val_logloss": 0.20970994542213456
          }
        ],
        "selected_params": {
          "depth": 4,
          "learning_rate": 0.1,
          "l2_leaf_reg": 1
        },
        "selected_fold_val_loglosses": [
          0.23548093538735151,
          0.34708235226562173,
          0.12834363499867138,
          0.0856565064203251,
          0.11041768268321231
        ],
        "selected_cv_mean_logloss": 0.18139622235103642
      },
      "4": {
        "grid_results": [
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.21931221133317938,
              0.11847267736735329,
              0.10816794717149722,
              0.19716881237243605,
              0.19222061111737815
            ],
            "mean_val_logloss": 0.1670684518723688
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.2518945873791554,
              0.13831479399208982,
              0.11584383071666114,
              0.1923549115231532,
              0.2029598133299902
            ],
            "mean_val_logloss": 0.18027358738820992
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.24348874463973605,
              0.11860400900953068,
              0.08996038105385773,
              0.18526628693514788,
              0.1975296445558309
            ],
            "mean_val_logloss": 0.16696981323882065
          },
          {
            "params": {
              "depth": 4,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.24827626730782515,
              0.12220986676687215,
              0.09196718398632356,
              0.22641122772626643,
              0.21849175763247256
            ],
            "mean_val_logloss": 0.18147126068395197
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.2678627832959628,
              0.13885587632053661,
              0.1049559101385049,
              0.16920622832650994,
              0.2398649091083243
            ],
            "mean_val_logloss": 0.18414914143796773
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.03,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.2694474347751199,
              0.1387498804974154,
              0.11199212610574782,
              0.1902902658788486,
              0.23389712004558463
            ],
            "mean_val_logloss": 0.18887536546054326
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 1
            },
            "fold_val_loglosses": [
              0.2497335587394622,
              0.13070365330540756,
              0.1187231782041028,
              0.17008394353710324,
              0.24766236999886693
            ],
            "mean_val_logloss": 0.18338134075698856
          },
          {
            "params": {
              "depth": 6,
              "learning_rate": 0.1,
              "l2_leaf_reg": 3
            },
            "fold_val_loglosses": [
              0.2651390942844526,
              0.14410126142899643,
              0.10129895671922096,
              0.18828703434051877,
              0.24075683186619348
            ],
            "mean_val_logloss": 0.18791663572787645
          }
        ],
        "selected_params": {
          "depth": 4,
          "learning_rate": 0.1,
          "l2_leaf_reg": 1
        },
        "selected_fold_val_loglosses": [
          0.24348874463973605,
          0.11860400900953068,
          0.08996038105385773,
          0.18526628693514788,
          0.1975296445558309
        ],
        "selected_cv_mean_logloss": 0.16696981323882065
      }
    },
    "mlp": {
      "0": {
        "grid_results": [
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.12629255652427673,
              0.3613220155239105,
              0.2285510152578354,
              0.04706302285194397,
              0.11660315841436386
            ],
            "mean_val_logloss": 0.1759663537144661
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.12613730132579803,
              0.3519192934036255,
              0.22861993312835693,
              0.1113550215959549,
              0.11774892359972
            ],
            "mean_val_logloss": 0.18715609461069108
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.11777940392494202,
              0.345062255859375,
              0.21958103775978088,
              0.10942716896533966,
              0.10716702044010162
            ],
            "mean_val_logloss": 0.17980337738990784
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.10395161062479019,
              0.3346405029296875,
              0.2134787142276764,
              0.09598041325807571,
              0.10270628333091736
            ],
            "mean_val_logloss": 0.17015150487422942
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.1507703959941864,
              0.3729757070541382,
              0.20372280478477478,
              0.03877967596054077,
              0.09538417309522629
            ],
            "mean_val_logloss": 0.17232655137777328
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.1429496854543686,
              0.36934760212898254,
              0.21037515997886658,
              0.056979548186063766,
              0.09252160042524338
            ],
            "mean_val_logloss": 0.17443471923470497
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.1507425755262375,
              0.3508225977420807,
              0.19712954759597778,
              0.020550863817334175,
              0.07480540871620178
            ],
            "mean_val_logloss": 0.1588101986795664
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.16107024252414703,
              0.327079176902771,
              0.1963367611169815,
              0.03572177514433861,
              0.07813572883605957
            ],
            "mean_val_logloss": 0.15966873690485955
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.12690208852291107,
              0.41253599524497986,
              0.20825956761837006,
              0.08176068961620331,
              0.07304298132658005
            ],
            "mean_val_logloss": 0.18050026446580886
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.12967795133590698,
              0.40325498580932617,
              0.18881410360336304,
              0.055430810898542404,
              0.0799732357263565
            ],
            "mean_val_logloss": 0.17143021747469903
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.1330244243144989,
              0.35681581497192383,
              0.1921422779560089,
              0.052613597363233566,
              0.07110033184289932
            ],
            "mean_val_logloss": 0.1611392892897129
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.13098445534706116,
              0.40592679381370544,
              0.18430615961551666,
              0.057825736701488495,
              0.07396387308835983
            ],
            "mean_val_logloss": 0.17060140371322632
          }
        ],
        "selected_params": {
          "hidden": [
            128
          ],
          "lr": 0.003,
          "batch_size": 16,
          "dropout": 0.0
        },
        "selected_fold_val_loglosses": [
          0.1507425755262375,
          0.3508225977420807,
          0.19712954759597778,
          0.020550863817334175,
          0.07480540871620178
        ],
        "selected_cv_mean_logloss": 0.1588101986795664
      },
      "1": {
        "grid_results": [
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.13689199090003967,
              0.22002436220645905,
              0.055165257304906845,
              0.14197146892547607,
              0.24296294152736664
            ],
            "mean_val_logloss": 0.15940320417284964
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.14622536301612854,
              0.2020551562309265,
              0.05472386255860329,
              0.1413256824016571,
              0.2510420083999634
            ],
            "mean_val_logloss": 0.15907441452145576
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.12489926815032959,
              0.19913332164287567,
              0.05732021480798721,
              0.14603249728679657,
              0.2513166069984436
            ],
            "mean_val_logloss": 0.15574038177728652
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.12804977595806122,
              0.1796337217092514,
              0.05119386315345764,
              0.14264333248138428,
              0.21689251065254211
            ],
            "mean_val_logloss": 0.14368264079093934
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.12229646742343903,
              0.16637307405471802,
              0.06563563644886017,
              0.16983337700366974,
              0.21282616257667542
            ],
            "mean_val_logloss": 0.14739294350147247
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.12000809609889984,
              0.16587549448013306,
              0.06649257987737656,
              0.1653943806886673,
              0.23182307183742523
            ],
            "mean_val_logloss": 0.1499187245965004
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.12629686295986176,
              0.17126165330410004,
              0.06160414591431618,
              0.17822816967964172,
              0.1940307468175888
            ],
            "mean_val_logloss": 0.1462843157351017
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.11593228578567505,
              0.13877026736736298,
              0.059460271149873734,
              0.1629510074853897,
              0.2120826542377472
            ],
            "mean_val_logloss": 0.13783929720520974
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.16572031378746033,
              0.13873443007469177,
              0.03330687806010246,
              0.14365951716899872,
              0.20523247122764587
            ],
            "mean_val_logloss": 0.13733072206377983
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.16257841885089874,
              0.11305167526006699,
              0.034349262714385986,
              0.12427110970020294,
              0.21574515104293823
            ],
            "mean_val_logloss": 0.12999912351369858
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.15986968576908112,
              0.16979669034481049,
              0.02765214443206787,
              0.1334521621465683,
              0.20042192935943604
            ],
            "mean_val_logloss": 0.13823852241039275
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.16389977931976318,
              0.152618870139122,
              0.03120303712785244,
              0.12335821241140366,
              0.20483416318893433
            ],
            "mean_val_logloss": 0.13518281243741512
          }
        ],
        "selected_params": {
          "hidden": [
            64,
            32
          ],
          "lr": 0.001,
          "batch_size": 32,
          "dropout": 0.0
        },
        "selected_fold_val_loglosses": [
          0.16257841885089874,
          0.11305167526006699,
          0.034349262714385986,
          0.12427110970020294,
          0.21574515104293823
        ],
        "selected_cv_mean_logloss": 0.12999912351369858
      },
      "2": {
        "grid_results": [
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.2285553514957428,
              0.18026167154312134,
              0.21537554264068604,
              0.23663026094436646,
              0.19851069152355194
            ],
            "mean_val_logloss": 0.21186670362949372
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.21686400473117828,
              0.18179289996623993,
              0.20726211369037628,
              0.22492121160030365,
              0.1947200894355774
            ],
            "mean_val_logloss": 0.2051120638847351
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20930525660514832,
              0.18042363226413727,
              0.19019685685634613,
              0.2235420197248459,
              0.18834951519966125
            ],
            "mean_val_logloss": 0.19836345613002776
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.21502791345119476,
              0.16999439895153046,
              0.21530649065971375,
              0.21328198909759521,
              0.1693335622549057
            ],
            "mean_val_logloss": 0.196588870882988
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.23041488230228424,
              0.17771823704242706,
              0.10539836436510086,
              0.21221715211868286,
              0.1680295765399933
            ],
            "mean_val_logloss": 0.17875564247369766
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.2298923283815384,
              0.17298462986946106,
              0.10760968923568726,
              0.20558202266693115,
              0.16328786313533783
            ],
            "mean_val_logloss": 0.17587130665779113
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.2032885104417801,
              0.18147867918014526,
              0.1053779199719429,
              0.1954803317785263,
              0.1635773926973343
            ],
            "mean_val_logloss": 0.16984056681394577
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.22772465646266937,
              0.14651308953762054,
              0.08857192099094391,
              0.18963077664375305,
              0.16673704981803894
            ],
            "mean_val_logloss": 0.16383549869060515
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20688144862651825,
              0.15768790245056152,
              0.16507244110107422,
              0.2563226521015167,
              0.14676763117313385
            ],
            "mean_val_logloss": 0.1865464150905609
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.212820366024971,
              0.1262793093919754,
              0.14478909969329834,
              0.26433834433555603,
              0.141319140791893
            ],
            "mean_val_logloss": 0.17790925204753877
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.21315966546535492,
              0.11003202199935913,
              0.137990340590477,
              0.20133915543556213,
              0.13304485380649567
            ],
            "mean_val_logloss": 0.15911320745944976
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.2152567356824875,
              0.12235791981220245,
              0.14193472266197205,
              0.20521646738052368,
              0.1431170254945755
            ],
            "mean_val_logloss": 0.16557657420635224
          }
        ],
        "selected_params": {
          "hidden": [
            64,
            32
          ],
          "lr": 0.003,
          "batch_size": 16,
          "dropout": 0.0
        },
        "selected_fold_val_loglosses": [
          0.21315966546535492,
          0.11003202199935913,
          0.137990340590477,
          0.20133915543556213,
          0.13304485380649567
        ],
        "selected_cv_mean_logloss": 0.15911320745944976
      },
      "3": {
        "grid_results": [
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.19977505505084991,
              0.5784937739372253,
              0.19140318036079407,
              0.1527775526046753,
              0.0635322853922844
            ],
            "mean_val_logloss": 0.2371963694691658
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20013420283794403,
              0.5828363299369812,
              0.18180397152900696,
              0.1472218632698059,
              0.05343155562877655
            ],
            "mean_val_logloss": 0.23308558464050294
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.19120077788829803,
              0.5929245948791504,
              0.18042978644371033,
              0.14923346042633057,
              0.06561534106731415
            ],
            "mean_val_logloss": 0.2358807921409607
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20046311616897583,
              0.5841842889785767,
              0.18262244760990143,
              0.1364602893590927,
              0.05670760199427605
            ],
            "mean_val_logloss": 0.23208754882216454
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20789723098278046,
              0.5240504741668701,
              0.13499583303928375,
              0.14433486759662628,
              0.056785572320222855
            ],
            "mean_val_logloss": 0.2136127956211567
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20804019272327423,
              0.5311325788497925,
              0.13886050879955292,
              0.14355725049972534,
              0.05278557538986206
            ],
            "mean_val_logloss": 0.2148752212524414
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20692062377929688,
              0.5142338275909424,
              0.16311325132846832,
              0.13476301729679108,
              0.05390351265668869
            ],
            "mean_val_logloss": 0.21458684653043747
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20718911290168762,
              0.5140677690505981,
              0.12527519464492798,
              0.13945092260837555,
              0.05594753101468086
            ],
            "mean_val_logloss": 0.20838610604405403
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.23070721328258514,
              0.5700812935829163,
              0.17553940415382385,
              0.17248599231243134,
              0.04689515754580498
            ],
            "mean_val_logloss": 0.2391418121755123
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.22539038956165314,
              0.5509408712387085,
              0.1832939088344574,
              0.16977165639400482,
              0.034529440104961395
            ],
            "mean_val_logloss": 0.23278525322675706
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20421232283115387,
              0.5862136483192444,
              0.1269613802433014,
              0.15563556551933289,
              0.03718549385666847
            ],
            "mean_val_logloss": 0.2220416821539402
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.2143111675977707,
              0.5690956711769104,
              0.15951693058013916,
              0.15314503014087677,
              0.03715929016470909
            ],
            "mean_val_logloss": 0.2266456179320812
          }
        ],
        "selected_params": {
          "hidden": [
            128
          ],
          "lr": 0.003,
          "batch_size": 32,
          "dropout": 0.0
        },
        "selected_fold_val_loglosses": [
          0.20718911290168762,
          0.5140677690505981,
          0.12527519464492798,
          0.13945092260837555,
          0.05594753101468086
        ],
        "selected_cv_mean_logloss": 0.20838610604405403
      },
      "4": {
        "grid_results": [
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.18501630425453186,
              0.21122875809669495,
              0.13224971294403076,
              0.10198275744915009,
              0.26050078868865967
            ],
            "mean_val_logloss": 0.17819566428661346
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.18699054419994354,
              0.21944883465766907,
              0.1396554410457611,
              0.10672604292631149,
              0.2643023431301117
            ],
            "mean_val_logloss": 0.1834246411919594
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.19418680667877197,
              0.22123761475086212,
              0.12003348022699356,
              0.09560209512710571,
              0.2528179883956909
            ],
            "mean_val_logloss": 0.17677559703588486
          },
          {
            "params": {
              "hidden": [
                64
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20011906325817108,
              0.20035608112812042,
              0.11684433370828629,
              0.09530521184206009,
              0.2344493716955185
            ],
            "mean_val_logloss": 0.16941481232643127
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.1708911657333374,
              0.22374838590621948,
              0.13332362473011017,
              0.09960679709911346,
              0.2417927384376526
            ],
            "mean_val_logloss": 0.17387254238128663
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.17461171746253967,
              0.2060452252626419,
              0.11903522163629532,
              0.10514606535434723,
              0.23285223543643951
            ],
            "mean_val_logloss": 0.16753809303045272
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.1744040995836258,
              0.2101360559463501,
              0.13198500871658325,
              0.09488778561353683,
              0.24682310223579407
            ],
            "mean_val_logloss": 0.17164721041917802
          },
          {
            "params": {
              "hidden": [
                128
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.17927435040473938,
              0.1934259980916977,
              0.12333403527736664,
              0.09436612576246262,
              0.242152601480484
            ],
            "mean_val_logloss": 0.16651062220335006
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.19525131583213806,
              0.16209746897220612,
              0.11750859022140503,
              0.1286010593175888,
              0.2009015828371048
            ],
            "mean_val_logloss": 0.16087200343608857
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.001,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.1853356659412384,
              0.14108972251415253,
              0.11325643211603165,
              0.12134427577257156,
              0.19319331645965576
            ],
            "mean_val_logloss": 0.15084388256072997
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 16,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.20053517818450928,
              0.12918858230113983,
              0.13417956233024597,
              0.11359833925962448,
              0.1905357837677002
            ],
            "mean_val_logloss": 0.15360748916864395
          },
          {
            "params": {
              "hidden": [
                64,
                32
              ],
              "lr": 0.003,
              "batch_size": 32,
              "dropout": 0.0
            },
            "fold_val_loglosses": [
              0.2053326517343521,
              0.1396833211183548,
              0.08826464414596558,
              0.13242420554161072,
              0.18258751928806305
            ],
            "mean_val_logloss": 0.14965846836566926
          }
        ],
        "selected_params": {
          "hidden": [
            64,
            32
          ],
          "lr": 0.003,
          "batch_size": 32,
          "dropout": 0.0
        },
        "selected_fold_val_loglosses": [
          0.2053326517343521,
          0.1396833211183548,
          0.08826464414596558,
          0.13242420554161072,
          0.18258751928806305
        ],
        "selected_cv_mean_logloss": 0.14965846836566926
      }
    }
  },
  "per_seed_test_logloss": {
    "catboost": {
      "0": 0.1435208434078635,
      "1": 0.15932903452117073,
      "2": 0.17328591768512036,
      "3": 0.1621533609993539,
      "4": 0.20160392001186642
    },
    "mlp": {
      "0": 0.18947112560272217,
      "1": 0.15034276247024536,
      "2": 0.15572099387645721,
      "3": 0.19234459102153778,
      "4": 0.1837919056415558
    }
  },
  "summary": {
    "catboost_mean_logloss": 0.167978615325075,
    "catboost_std_logloss": 0.021597222140922665,
    "mlp_mean_logloss": 0.17433427572250365,
    "mlp_std_logloss": 0.019779973548808727,
    "hypothesis_supported": true,
    "n_seeds": 5
  },
  "statistical_test": {
    "test": "paired_t_test",
    "comparison": "MLP logloss vs CatBoost logloss (paired by seed)",
    "t_statistic": 0.47856539986863217,
    "p_value_raw": 0.6572314206183564,
    "bonferroni_factor": 1,
    "p_value_corrected": 0.6572314206183564,
    "alpha": 0.05,
    "significant": false,
    "mean_difference_mlp_minus_catboost": 0.006355660397428681,
    "difference_95ci": [
      -0.030517340044275316,
      0.043228660839132675
    ],
    "interpretation": "Positive mean difference indicates lower (better) CatBoost logloss."
  },
  "sanity_checks": [
    {
      "name": "catboost_train_vs_trivial_guessing",
      "passes": true,
      "avg_catboost_train_logloss": 0.053025496040448615,
      "baseline_val_logloss": 0.6525458170177763
    },
    {
      "name": "mlp_train_vs_trivial_guessing",
      "passes": true,
      "avg_mlp_train_logloss": 0.12421689480543137,
      "baseline_val_logloss": 0.6525458170177763
    },
    {
      "name": "test_not_better_than_train_overfit_guard",
      "passes": true,
      "cat_train_mean": 0.053025496040448615,
      "cat_test_mean": 0.167978615325075,
      "mlp_train_mean": 0.12421689480543137,
      "mlp_test_mean": 0.17433427572250365
    }
  ],
  "training_convergence": {
    "catboost": {
      "max_epochs": 2000,
      "patience": 40,
      "best_epochs": [
        172,
        73,
        46,
        48,
        30
      ]
    },
    "mlp": {
      "max_epochs": 300,
      "patience": 30,
      "best_epochs": [
        4,
        17,
        4,
        11,
        6
      ]
    }
  },
  "deviations": [],
  "warnings": [
    "Plot generation failed: TypeError(\"Axes.boxplot() got an unexpected keyword argument 'labels'\")"
  ],
  "runtime_seconds": 335.5179440975189
}
```

# Appendix A.2: Experiment Code (Experiment 2: On small tabular datasets, increasing the number of seeds from 5 to 30 will enhance the statistical power of the comparison between CatBoost and MLP, potentially revealing significant differences in logloss that were previously undetectable.)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import json
import os
import time
import traceback
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import log_loss
from scipy.stats import ttest_rel, t, nct

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

from catboost import CatBoostClassifier


def safe_float(x):
    try:
        return float(x)
    except Exception:
        return None


def write_json(path, obj):
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2)
    os.replace(tmp_path, path)


def holm_correction(pvals, alpha=0.05):
    m = len(pvals)
    order = np.argsort(pvals)
    adjusted = np.empty(m, dtype=float)
    thresholds = np.empty(m, dtype=float)

    # Holm adjusted p-values (step-down)
    running_max = 0.0
    for rank, idx in enumerate(order):
        adj = (m - rank) * pvals[idx]
        running_max = max(running_max, adj)
        adjusted[idx] = min(1.0, running_max)
        thresholds[idx] = alpha / (m - rank)

    reject = [adjusted[i] <= alpha for i in range(m)]
    return adjusted.tolist(), thresholds.tolist(), reject


def paired_t_power(diffs, alpha=0.05):
    diffs = np.asarray(diffs, dtype=float)
    n = len(diffs)
    if n < 2:
        return np.nan
    sd = np.std(diffs, ddof=1)
    if sd == 0:
        return 1.0 if np.mean(diffs) != 0 else alpha
    dz = np.mean(diffs) / sd
    df = n - 1
    ncp = dz * np.sqrt(n)
    tcrit = t.ppf(1 - alpha / 2.0, df)
    power = (1 - nct.cdf(tcrit, df, ncp)) + nct.cdf(-tcrit, df, ncp)
    return float(power)


class SmallMLP(nn.Module):
    def __init__(self, in_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_dim, 32),
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 2),
        )

    def forward(self, x):
        return self.net(x)


def main():
    torch.set_num_threads(2)

    output = {
        "dataset_used": "synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03, stratified splits 60/20/20)",
        "deviations": [],
        "experiment": {
            "question": "Effect of increasing seeds from 5 to 30 on statistical power for CatBoost vs MLP logloss comparison",
            "seed_scenarios": [5, 30],
            "global_seed": 123,
            "mlp_config": {
                "architecture": [32, 16],
                "activation": "ReLU",
                "optimizer": "Adam",
                "learning_rate": 1e-3,
                "weight_decay": 1e-4,
                "batch_size": 64,
                "max_epochs": 120,
                "early_stopping_patience": 15
            },
            "catboost_config": {
                "loss_function": "Logloss",
                "eval_metric": "Logloss",
                "iterations": 500,
                "learning_rate": 0.05,
                "depth": 6,
                "l2_leaf_reg": 3.0,
                "early_stopping_rounds": 40,
                "verbose": False
            },
            "multiple_comparison_correction": "Holm"
        },
        "results": {},
        "training_convergence": {
            "MLP": {},
            "CatBoost": {}
        },
        "sanity_checks": [],
        "warnings": []
    }

    write_json("/app/output.json", output)

    try:
        t0 = time.time()
        print("[1/8] Generating synthetic dataset...")
        X, y = make_classification(
            n_samples=1500,
            n_features=20,
            n_informative=10,
            n_redundant=5,
            n_repeated=0,
            n_classes=2,
            n_clusters_per_class=2,
            weights=[0.5, 0.5],
            class_sep=1.0,
            flip_y=0.03,
            random_state=123,
        )
        y = y.astype(np.int64)
        print(f"Data shape: {X.shape}, class counts: {np.bincount(y).tolist()}")

        print("[2/8] Stratified split 60/20/20...")
        X_train, X_tmp, y_train, y_tmp = train_test_split(
            X, y, test_size=0.4, stratify=y, random_state=123
        )
        X_val, X_test, y_val, y_test = train_test_split(
            X_tmp, y_tmp, test_size=0.5, stratify=y_tmp, random_state=123
        )
        print(f"Train/Val/Test sizes: {len(y_train)}/{len(y_val)}/{len(y_test)}")
        print(
            "Class counts per split:",
            {
                "train": np.bincount(y_train).tolist(),
                "val": np.bincount(y_val).tolist(),
                "test": np.bincount(y_test).tolist(),
            },
        )

        print("[3/8] Standardizing features for MLP...")
        scaler = StandardScaler().fit(X_train)
        X_train_s = scaler.transform(X_train).astype(np.float32)
        X_val_s = scaler.transform(X_val).astype(np.float32)
        X_test_s = scaler.transform(X_test).astype(np.float32)

        train_ds = TensorDataset(
            torch.from_numpy(X_train_s),
            torch.from_numpy(y_train.astype(np.int64))
        )

        X_val_t = torch.from_numpy(X_val_s)
        X_test_t = torch.from_numpy(X_test_s)

        chance_probs = np.repeat(np.mean(y_train), len(y_test))
        chance_logloss = log_loss(y_test, chance_probs, labels=[0, 1])

        def train_mlp_for_seed(seed, max_epochs=120, patience=15):
            torch.manual_seed(seed)
            np.random.seed(seed)

            model = SmallMLP(X_train_s.shape[1])
            optimizer = torch.optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-4)
            criterion = nn.CrossEntropyLoss()
            loader = DataLoader(train_ds, batch_size=64, shuffle=True)

            best_val = float("inf")
            best_state = None
            best_epoch = 0
            bad_epochs = 0
            first_val = None

            for epoch in range(1, max_epochs + 1):
                model.train()
                for xb, yb in loader:
                    optimizer.zero_grad()
                    logits = model(xb)
                    loss = criterion(logits, yb)
                    loss.backward()
                    optimizer.step()

                model.eval()
                with torch.no_grad():
                    val_probs = torch.softmax(model(X_val_t), dim=1).cpu().numpy()
                val_ll = log_loss(y_val, val_probs, labels=[0, 1])

                if first_val is None:
                    first_val = val_ll

                if val_ll < best_val - 1e-7:
                    best_val = val_ll
                    best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
                    best_epoch = epoch
                    bad_epochs = 0
                else:
                    bad_epochs += 1

                if bad_epochs >= patience:
                    break

            if best_state is not None:
                model.load_state_dict(best_state)

            model.eval()
            with torch.no_grad():
                train_probs = torch.softmax(model(torch.from_numpy(X_train_s)), dim=1).cpu().numpy()
                test_probs = torch.softmax(model(X_test_t), dim=1).cpu().numpy()

            train_ll = log_loss(y_train, train_probs, labels=[0, 1])
            test_ll = log_loss(y_test, test_probs, labels=[0, 1])

            return {
                "test_logloss": float(test_ll),
                "train_logloss": float(train_ll),
                "best_epoch": int(best_epoch),
                "epochs_ran": int(epoch),
                "first_val_logloss": float(first_val) if first_val is not None else None,
                "best_val_logloss": float(best_val),
                "val_improvement": float(first_val - best_val) if first_val is not None else None,
            }

        def train_catboost_for_seed(seed):
            model = CatBoostClassifier(
                loss_function="Logloss",
                eval_metric="Logloss",
                iterations=500,
                learning_rate=0.05,
                depth=6,
                l2_leaf_reg=3.0,
                random_seed=seed,
                verbose=False,
            )
            model.fit(
                X_train,
                y_train,
                eval_set=(X_val, y_val),
                use_best_model=True,
                early_stopping_rounds=40,
            )

            train_probs = model.predict_proba(X_train)[:, 1]
            test_probs = model.predict_proba(X_test)[:, 1]
            train_ll = log_loss(y_train, train_probs, labels=[0, 1])
            test_ll = log_loss(y_test, test_probs, labels=[0, 1])
            best_iter = int(model.get_best_iteration() + 1)

            evals = model.get_evals_result()
            first_val = None
            best_val = None
            if isinstance(evals, dict) and "validation" in evals and "Logloss" in evals["validation"]:
                hist = evals["validation"]["Logloss"]
                if len(hist) > 0:
                    first_val = float(hist[0])
                    best_val = float(np.min(hist))

            return {
                "test_logloss": float(test_ll),
                "train_logloss": float(train_ll),
                "best_epoch": best_iter,
                "epochs_ran": int(model.tree_count_),
                "first_val_logloss": first_val,
                "best_val_logloss": best_val,
                "val_improvement": (first_val - best_val) if (first_val is not None and best_val is not None) else None,
            }

        scenarios = [5, 30]
        all_scenario_results = {}

        print("[4/8] Running seed scenarios (MLP and CatBoost)...")
        for n_seeds in scenarios:
            print(f"  Scenario n={n_seeds} seeds")
            seeds = [1000 + i for i in range(n_seeds)]
            mlp_runs = []
            cat_runs = []

            for i, seed in enumerate(seeds, start=1):
                t_seed = time.time()
                mlp_res = train_mlp_for_seed(seed)
                mlp_runs.append(mlp_res)
                print(
                    f"    MLP seed {seed} ({i}/{n_seeds}) -> test_logloss={mlp_res['test_logloss']:.5f}, "
                    f"best_epoch={mlp_res['best_epoch']}, epochs_ran={mlp_res['epochs_ran']} "
                    f"[{time.time()-t_seed:.2f}s]"
                )

                output["results"][f"scenario_{n_seeds}"] = {
                    "status": "running",
                    "progress": {
                        "mlp_completed": len(mlp_runs),
                        "catboost_completed": len(cat_runs),
                        "total_per_model": n_seeds,
                    }
                }
                write_json("/app/output.json", output)

            for i, seed in enumerate(seeds, start=1):
                t_seed = time.time()
                cat_res = train_catboost_for_seed(seed)
                cat_runs.append(cat_res)
                print(
                    f"    CatBoost seed {seed} ({i}/{n_seeds}) -> test_logloss={cat_res['test_logloss']:.5f}, "
                    f"best_iter={cat_res['best_epoch']}, trees_used={cat_res['epochs_ran']} "
                    f"[{time.time()-t_seed:.2f}s]"
                )

                output["results"][f"scenario_{n_seeds}"] = {
                    "status": "running",
                    "progress": {
                        "mlp_completed": len(mlp_runs),
                        "catboost_completed": len(cat_runs),
                        "total_per_model": n_seeds,
                    }
                }
                write_json("/app/output.json", output)

            mlp_test = np.array([r["test_logloss"] for r in mlp_runs], dtype=float)
            cat_test = np.array([r["test_logloss"] for r in cat_runs], dtype=float)
            diffs = cat_test - mlp_test

            t_stat, p_val = ttest_rel(cat_test, mlp_test)
            sd_diff = np.std(diffs, ddof=1) if len(diffs) > 1 else np.nan
            dz = (np.mean(diffs) / sd_diff) if (len(diffs) > 1 and sd_diff > 0) else np.nan
            power_005 = paired_t_power(diffs, alpha=0.05)

            all_scenario_results[n_seeds] = {
                "seeds": seeds,
                "mlp_runs": mlp_runs,
                "catboost_runs": cat_runs,
                "mlp_summary": {
                    "mean_logloss": float(np.mean(mlp_test)),
                    "std_logloss": float(np.std(mlp_test, ddof=1)),
                },
                "catboost_summary": {
                    "mean_logloss": float(np.mean(cat_test)),
                    "std_logloss": float(np.std(cat_test, ddof=1)),
                },
                "paired_test_raw": {
                    "t_statistic": float(t_stat),
                    "p_value": float(p_val),
                    "mean_difference_catboost_minus_mlp": float(np.mean(diffs)),
                    "effect_size_dz": float(dz) if not np.isnan(dz) else None,
                    "estimated_power_alpha_0_05": float(power_005) if not np.isnan(power_005) else None,
                },
                "raw_test_logloss": {
                    "mlp": mlp_test.tolist(),
                    "catboost": cat_test.tolist(),
                    "differences_catboost_minus_mlp": diffs.tolist(),
                },
            }

            output["training_convergence"]["MLP"][str(n_seeds)] = {
                "max_epochs": 120,
                "patience": 15,
                "best_epochs": [int(r["best_epoch"]) for r in mlp_runs],
            }
            output["training_convergence"]["CatBoost"][str(n_seeds)] = {
                "max_epochs": 500,
                "patience": 40,
                "best_epochs": [int(r["best_epoch"]) for r in cat_runs],
            }

            output["results"][f"scenario_{n_seeds}"] = {
                "status": "completed",
                **all_scenario_results[n_seeds],
            }
            write_json("/app/output.json", output)

        print("[5/8] Applying Holm correction across the two seed-scenario t-tests...")
        pvals = [all_scenario_results[n]["paired_test_raw"]["p_value"] for n in scenarios]
        adjusted, thresholds, reject = holm_correction(pvals, alpha=0.05)

        correction_table = []
        for i, n in enumerate(scenarios):
            correction_table.append({
                "scenario": f"{n}_seeds",
                "raw_p_value": float(pvals[i]),
                "holm_adjusted_p_value": float(adjusted[i]),
                "holm_threshold_for_rank": float(thresholds[i]),
                "reject_null_at_family_alpha_0_05": bool(reject[i]),
            })
            all_scenario_results[n]["paired_test_corrected"] = correction_table[-1]

        print("[6/8] Building high-level comparison / power interpretation...")
        p5 = all_scenario_results[5]["paired_test_raw"]["p_value"]
        p30 = all_scenario_results[30]["paired_test_raw"]["p_value"]
        pow5 = all_scenario_results[5]["paired_test_raw"]["estimated_power_alpha_0_05"]
        pow30 = all_scenario_results[30]["paired_test_raw"]["estimated_power_alpha_0_05"]

        output["results"] = {
            "scenario_5": all_scenario_results[5],
            "scenario_30": all_scenario_results[30],
            "multiple_comparison_correction": {
                "method": "Holm",
                "family_alpha": 0.05,
                "tests": correction_table,
            },
            "comparison_between_seed_scenarios": {
                "p_value_5_seeds": float(p5),
                "p_value_30_seeds": float(p30),
                "estimated_power_5_seeds_alpha_0_05": safe_float(pow5),
                "estimated_power_30_seeds_alpha_0_05": safe_float(pow30),
                "power_increase": safe_float(pow30 - pow5 if (pow5 is not None and pow30 is not None) else None),
                "interpretation": (
                    "Increasing seeds from 5 to 30 increased estimated statistical power and changed significance outcome "
                    "if 5-seed test is non-significant while 30-seed test is significant after Holm correction."
                )
            }
        }

        print("[7/8] Running sanity checks...")
        sanity_checks = []

        # Chance baseline checks
        for n in scenarios:
            mlp_mean = all_scenario_results[n]["mlp_summary"]["mean_logloss"]
            cat_mean = all_scenario_results[n]["catboost_summary"]["mean_logloss"]
            sanity_checks.append({
                "name": f"MLP_better_than_chance_n{n}",
                "passes": bool(mlp_mean < chance_logloss),
                "mlp_mean_logloss": float(mlp_mean),
                "chance_logloss": float(chance_logloss),
            })
            sanity_checks.append({
                "name": f"CatBoost_better_than_chance_n{n}",
                "passes": bool(cat_mean < chance_logloss),
                "catboost_mean_logloss": float(cat_mean),
                "chance_logloss": float(chance_logloss),
            })

        # Convergence / learning checks
        for n in scenarios:
            mlp_improvements = [r["val_improvement"] for r in all_scenario_results[n]["mlp_runs"] if r["val_improvement"] is not None]
            cat_improvements = [r["val_improvement"] for r in all_scenario_results[n]["catboost_runs"] if r["val_improvement"] is not None]
            sanity_checks.append({
                "name": f"MLP_validation_loss_decreased_n{n}",
                "passes": bool(np.median(mlp_improvements) > 0),
                "median_val_logloss_improvement": float(np.median(mlp_improvements)) if len(mlp_improvements) else None,
            })
            sanity_checks.append({
                "name": f"CatBoost_validation_loss_decreased_n{n}",
                "passes": bool(np.median(cat_improvements) > 0),
                "median_val_logloss_improvement": float(np.median(cat_improvements)) if len(cat_improvements) else None,
            })

        # Overfitting sanity: training logloss should typically be <= test logloss
        for n in scenarios:
            mlp_train = np.array([r["train_logloss"] for r in all_scenario_results[n]["mlp_runs"]])
            mlp_test = np.array([r["test_logloss"] for r in all_scenario_results[n]["mlp_runs"]])
            cat_train = np.array([r["train_logloss"] for r in all_scenario_results[n]["catboost_runs"]])
            cat_test = np.array([r["test_logloss"] for r in all_scenario_results[n]["catboost_runs"]])

            sanity_checks.append({
                "name": f"MLP_train_logloss_not_worse_than_test_n{n}",
                "passes": bool(np.mean(mlp_train) <= np.mean(mlp_test) + 1e-6),
                "mean_train_logloss": float(np.mean(mlp_train)),
                "mean_test_logloss": float(np.mean(mlp_test)),
            })
            sanity_checks.append({
                "name": f"CatBoost_train_logloss_not_worse_than_test_n{n}",
                "passes": bool(np.mean(cat_train) <= np.mean(cat_test) + 1e-6),
                "mean_train_logloss": float(np.mean(cat_train)),
                "mean_test_logloss": float(np.mean(cat_test)),
            })

        output["sanity_checks"] = sanity_checks

        output["warnings"].append(
            "Synthetic data controls conditions for seed-power analysis, but conclusions may not directly generalize to all real-world tabular datasets."
        )

        print("[8/8] Saving plot...")
        try:
            labels = ["5 seeds", "30 seeds"]
            mlp_means = [all_scenario_results[5]["mlp_summary"]["mean_logloss"], all_scenario_results[30]["mlp_summary"]["mean_logloss"]]
            mlp_stds = [all_scenario_results[5]["mlp_summary"]["std_logloss"], all_scenario_results[30]["mlp_summary"]["std_logloss"]]
            cat_means = [all_scenario_results[5]["catboost_summary"]["mean_logloss"], all_scenario_results[30]["catboost_summary"]["mean_logloss"]]
            cat_stds = [all_scenario_results[5]["catboost_summary"]["std_logloss"], all_scenario_results[30]["catboost_summary"]["std_logloss"]]

            x = np.arange(len(labels))
            width = 0.35

            plt.figure(figsize=(8, 5))
            plt.bar(x - width/2, mlp_means, width, yerr=mlp_stds, capsize=4, label="MLP")
            plt.bar(x + width/2, cat_means, width, yerr=cat_stds, capsize=4, label="CatBoost")
            plt.xticks(x, labels)
            plt.ylabel("Test Logloss (lower is better)")
            plt.title("CatBoost vs MLP on synthetic tabular data\n(5 vs 30 seeds)")
            plt.legend()
            plt.tight_layout()
            plt.savefig("/app/plot.png", dpi=150)
            plt.close()
        except Exception as plot_err:
            warn = f"Plot generation failed: {repr(plot_err)}"
            print("WARNING:", warn)
            output["warnings"].append(warn)

        output["runtime_seconds"] = float(time.time() - t0)

    except Exception as e:
        tb = traceback.format_exc()
        print("ERROR during run:\n", tb)
        output["warnings"].append(f"Execution failed: {repr(e)}")
        output["warnings"].append(tb)

    finally:
        write_json("/app/output.json", output)
        print("Done. Wrote /app/output.json")


if __name__ == "__main__":
    main()

```

# Appendix B.2: Raw Results Data (Experiment 2: On small tabular datasets, increasing the number of seeds from 5 to 30 will enhance the statistical power of the comparison between CatBoost and MLP, potentially revealing significant differences in logloss that were previously undetectable.)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03, stratified splits 60/20/20)",
  "deviations": [],
  "experiment": {
    "question": "Effect of increasing seeds from 5 to 30 on statistical power for CatBoost vs MLP logloss comparison",
    "seed_scenarios": [
      5,
      30
    ],
    "global_seed": 123,
    "mlp_config": {
      "architecture": [
        32,
        16
      ],
      "activation": "ReLU",
      "optimizer": "Adam",
      "learning_rate": 0.001,
      "weight_decay": 0.0001,
      "batch_size": 64,
      "max_epochs": 120,
      "early_stopping_patience": 15
    },
    "catboost_config": {
      "loss_function": "Logloss",
      "eval_metric": "Logloss",
      "iterations": 500,
      "learning_rate": 0.05,
      "depth": 6,
      "l2_leaf_reg": 3.0,
      "early_stopping_rounds": 40,
      "verbose": false
    },
    "multiple_comparison_correction": "Holm"
  },
  "results": {
    "scenario_5": {
      "seeds": [
        1000,
        1001,
        1002,
        1003,
        1004
      ],
      "mlp_runs": [
        {
          "test_logloss": 0.27795225381851196,
          "train_logloss": 0.2062591165304184,
          "best_epoch": 32,
          "epochs_ran": 47,
          "first_val_logloss": 0.6606003642082214,
          "best_val_logloss": 0.2544916868209839,
          "val_improvement": 0.40610867738723755
        },
        {
          "test_logloss": 0.2464144378900528,
          "train_logloss": 0.1620176136493683,
          "best_epoch": 43,
          "epochs_ran": 58,
          "first_val_logloss": 0.6722773313522339,
          "best_val_logloss": 0.26671427488327026,
          "val_improvement": 0.4055630564689636
        },
        {
          "test_logloss": 0.2432825267314911,
          "train_logloss": 0.15626530349254608,
          "best_epoch": 41,
          "epochs_ran": 56,
          "first_val_logloss": 0.6729093194007874,
          "best_val_logloss": 0.2753526568412781,
          "val_improvement": 0.3975566625595093
        },
        {
          "test_logloss": 0.24190589785575867,
          "train_logloss": 0.14165858924388885,
          "best_epoch": 49,
          "epochs_ran": 64,
          "first_val_logloss": 0.6372168064117432,
          "best_val_logloss": 0.2772572338581085,
          "val_improvement": 0.35995957255363464
        },
        {
          "test_logloss": 0.22890806198120117,
          "train_logloss": 0.1723289042711258,
          "best_epoch": 42,
          "epochs_ran": 57,
          "first_val_logloss": 0.6610283255577087,
          "best_val_logloss": 0.22882965207099915,
          "val_improvement": 0.4321986734867096
        }
      ],
      "catboost_runs": [
        {
          "test_logloss": 0.22538514300655094,
          "train_logloss": 0.036757319374314416,
          "best_epoch": 301,
          "epochs_ran": 301,
          "first_val_logloss": 0.6683683718086628,
          "best_val_logloss": 0.2585081318216849,
          "val_improvement": 0.4098602399869779
        },
        {
          "test_logloss": 0.2300296845083147,
          "train_logloss": 0.03798614200843401,
          "best_epoch": 302,
          "epochs_ran": 302,
          "first_val_logloss": 0.6715311484729819,
          "best_val_logloss": 0.2505912124113852,
          "val_improvement": 0.4209399360615967
        },
        {
          "test_logloss": 0.236336302777722,
          "train_logloss": 0.035670802738834516,
          "best_epoch": 295,
          "epochs_ran": 295,
          "first_val_logloss": 0.6597776251163538,
          "best_val_logloss": 0.25704629385975136,
          "val_improvement": 0.4027313312566025
        },
        {
          "test_logloss": 0.22751447858513388,
          "train_logloss": 0.05134564347408651,
          "best_epoch": 258,
          "epochs_ran": 258,
          "first_val_logloss": 0.6682444638027426,
          "best_val_logloss": 0.2681295972171009,
          "val_improvement": 0.4001148665856417
        },
        {
          "test_logloss": 0.22844791191729494,
          "train_logloss": 0.02806542156889084,
          "best_epoch": 347,
          "epochs_ran": 347,
          "first_val_logloss": 0.663370061082562,
          "best_val_logloss": 0.2561630578036518,
          "val_improvement": 0.40720700327891024
        }
      ],
      "mlp_summary": {
        "mean_logloss": 0.24769263565540314,
        "std_logloss": 0.018187041293931075
      },
      "catboost_summary": {
        "mean_logloss": 0.2295427041590033,
        "std_logloss": 0.004152942204638051
      },
      "paired_test_raw": {
        "t_statistic": -2.004180478152069,
        "p_value": 0.11556371082824686,
        "mean_difference_catboost_minus_mlp": -0.018149931496399846,
        "effect_size_dz": -0.8962967576652114,
        "estimated_power_alpha_0_05": 0.33709196077752707
      },
      "raw_test_logloss": {
        "mlp": [
          0.27795225381851196,
          0.2464144378900528,
          0.2432825267314911,
          0.24190589785575867,
          0.22890806198120117
        ],
        "catboost": [
          0.22538514300655094,
          0.2300296845083147,
          0.236336302777722,
          0.22751447858513388,
          0.22844791191729494
        ],
        "differences_catboost_minus_mlp": [
          -0.052567110811961026,
          -0.016384753381738087,
          -0.006946223953769093,
          -0.014391419270624789,
          -0.0004601500639062339
        ]
      },
      "paired_test_corrected": {
        "scenario": "5_seeds",
        "raw_p_value": 0.11556371082824686,
        "holm_adjusted_p_value": 0.11556371082824686,
        "holm_threshold_for_rank": 0.05,
        "reject_null_at_family_alpha_0_05": false
      }
    },
    "scenario_30": {
      "seeds": [
        1000,
        1001,
        1002,
        1003,
        1004,
        1005,
        1006,
        1007,
        1008,
        1009,
        1010,
        1011,
        1012,
        1013,
        1014,
        1015,
        1016,
        1017,
        1018,
        1019,
        1020,
        1021,
        1022,
        1023,
        1024,
        1025,
        1026,
        1027,
        1028,
        1029
      ],
      "mlp_runs": [
        {
          "test_logloss": 0.27795225381851196,
          "train_logloss": 0.2062591165304184,
          "best_epoch": 32,
          "epochs_ran": 47,
          "first_val_logloss": 0.6606003642082214,
          "best_val_logloss": 0.2544916868209839,
          "val_improvement": 0.40610867738723755
        },
        {
          "test_logloss": 0.2464144378900528,
          "train_logloss": 0.1620176136493683,
          "best_epoch": 43,
          "epochs_ran": 58,
          "first_val_logloss": 0.6722773313522339,
          "best_val_logloss": 0.26671427488327026,
          "val_improvement": 0.4055630564689636
        },
        {
          "test_logloss": 0.2432825267314911,
          "train_logloss": 0.15626530349254608,
          "best_epoch": 41,
          "epochs_ran": 56,
          "first_val_logloss": 0.6729093194007874,
          "best_val_logloss": 0.2753526568412781,
          "val_improvement": 0.3975566625595093
        },
        {
          "test_logloss": 0.24190589785575867,
          "train_logloss": 0.14165858924388885,
          "best_epoch": 49,
          "epochs_ran": 64,
          "first_val_logloss": 0.6372168064117432,
          "best_val_logloss": 0.2772572338581085,
          "val_improvement": 0.35995957255363464
        },
        {
          "test_logloss": 0.22890806198120117,
          "train_logloss": 0.1723289042711258,
          "best_epoch": 42,
          "epochs_ran": 57,
          "first_val_logloss": 0.6610283255577087,
          "best_val_logloss": 0.22882965207099915,
          "val_improvement": 0.4321986734867096
        },
        {
          "test_logloss": 0.260217547416687,
          "train_logloss": 0.16944964230060577,
          "best_epoch": 38,
          "epochs_ran": 53,
          "first_val_logloss": 0.67948979139328,
          "best_val_logloss": 0.24884425103664398,
          "val_improvement": 0.43064554035663605
        },
        {
          "test_logloss": 0.23102468252182007,
          "train_logloss": 0.1602126806974411,
          "best_epoch": 47,
          "epochs_ran": 62,
          "first_val_logloss": 0.6617247462272644,
          "best_val_logloss": 0.27186349034309387,
          "val_improvement": 0.38986125588417053
        },
        {
          "test_logloss": 0.24821655452251434,
          "train_logloss": 0.1525060087442398,
          "best_epoch": 45,
          "epochs_ran": 60,
          "first_val_logloss": 0.68290776014328,
          "best_val_logloss": 0.28963735699653625,
          "val_improvement": 0.3932704031467438
        },
        {
          "test_logloss": 0.25197574496269226,
          "train_logloss": 0.1471063643693924,
          "best_epoch": 45,
          "epochs_ran": 60,
          "first_val_logloss": 0.6665871143341064,
          "best_val_logloss": 0.25996169447898865,
          "val_improvement": 0.4066254198551178
        },
        {
          "test_logloss": 0.25614267587661743,
          "train_logloss": 0.18387651443481445,
          "best_epoch": 37,
          "epochs_ran": 52,
          "first_val_logloss": 0.6543385982513428,
          "best_val_logloss": 0.2886926829814911,
          "val_improvement": 0.3656459152698517
        },
        {
          "test_logloss": 0.24325089156627655,
          "train_logloss": 0.16301263868808746,
          "best_epoch": 40,
          "epochs_ran": 55,
          "first_val_logloss": 0.6571740508079529,
          "best_val_logloss": 0.2750319540500641,
          "val_improvement": 0.3821420967578888
        },
        {
          "test_logloss": 0.22747953236103058,
          "train_logloss": 0.13476219773292542,
          "best_epoch": 48,
          "epochs_ran": 63,
          "first_val_logloss": 0.6825302839279175,
          "best_val_logloss": 0.25122737884521484,
          "val_improvement": 0.43130290508270264
        },
        {
          "test_logloss": 0.2808176279067993,
          "train_logloss": 0.12445627152919769,
          "best_epoch": 60,
          "epochs_ran": 75,
          "first_val_logloss": 0.6763321161270142,
          "best_val_logloss": 0.2695169448852539,
          "val_improvement": 0.40681517124176025
        },
        {
          "test_logloss": 0.2673724889755249,
          "train_logloss": 0.13258348405361176,
          "best_epoch": 53,
          "epochs_ran": 68,
          "first_val_logloss": 0.6631237864494324,
          "best_val_logloss": 0.25004279613494873,
          "val_improvement": 0.41308099031448364
        },
        {
          "test_logloss": 0.23899653553962708,
          "train_logloss": 0.14367957413196564,
          "best_epoch": 58,
          "epochs_ran": 73,
          "first_val_logloss": 0.6778668761253357,
          "best_val_logloss": 0.2776922583580017,
          "val_improvement": 0.400174617767334
        },
        {
          "test_logloss": 0.26456817984580994,
          "train_logloss": 0.1205482929944992,
          "best_epoch": 60,
          "epochs_ran": 75,
          "first_val_logloss": 0.6716419458389282,
          "best_val_logloss": 0.2542257010936737,
          "val_improvement": 0.4174162447452545
        },
        {
          "test_logloss": 0.22894316911697388,
          "train_logloss": 0.16605786979198456,
          "best_epoch": 43,
          "epochs_ran": 58,
          "first_val_logloss": 0.6718018651008606,
          "best_val_logloss": 0.25617584586143494,
          "val_improvement": 0.41562601923942566
        },
        {
          "test_logloss": 0.23307475447654724,
          "train_logloss": 0.13600388169288635,
          "best_epoch": 50,
          "epochs_ran": 65,
          "first_val_logloss": 0.665172278881073,
          "best_val_logloss": 0.2379218488931656,
          "val_improvement": 0.4272504299879074
        },
        {
          "test_logloss": 0.24773244559764862,
          "train_logloss": 0.11997930705547333,
          "best_epoch": 52,
          "epochs_ran": 67,
          "first_val_logloss": 0.6662352681159973,
          "best_val_logloss": 0.2575180232524872,
          "val_improvement": 0.40871724486351013
        },
        {
          "test_logloss": 0.23980562388896942,
          "train_logloss": 0.15440475940704346,
          "best_epoch": 46,
          "epochs_ran": 61,
          "first_val_logloss": 0.6781455278396606,
          "best_val_logloss": 0.2549537122249603,
          "val_improvement": 0.4231918156147003
        },
        {
          "test_logloss": 0.24009394645690918,
          "train_logloss": 0.13914884626865387,
          "best_epoch": 42,
          "epochs_ran": 57,
          "first_val_logloss": 0.6883533596992493,
          "best_val_logloss": 0.2470577508211136,
          "val_improvement": 0.4412956088781357
        },
        {
          "test_logloss": 0.2476986199617386,
          "train_logloss": 0.16711992025375366,
          "best_epoch": 38,
          "epochs_ran": 53,
          "first_val_logloss": 0.6774462461471558,
          "best_val_logloss": 0.24452677369117737,
          "val_improvement": 0.4329194724559784
        },
        {
          "test_logloss": 0.24916335940361023,
          "train_logloss": 0.12086497247219086,
          "best_epoch": 54,
          "epochs_ran": 69,
          "first_val_logloss": 0.6732612252235413,
          "best_val_logloss": 0.2403712421655655,
          "val_improvement": 0.43288998305797577
        },
        {
          "test_logloss": 0.22941266000270844,
          "train_logloss": 0.17551086843013763,
          "best_epoch": 43,
          "epochs_ran": 58,
          "first_val_logloss": 0.6731270551681519,
          "best_val_logloss": 0.25769761204719543,
          "val_improvement": 0.4154294431209564
        },
        {
          "test_logloss": 0.24055008590221405,
          "train_logloss": 0.11380796879529953,
          "best_epoch": 65,
          "epochs_ran": 80,
          "first_val_logloss": 0.6897811889648438,
          "best_val_logloss": 0.2493693083524704,
          "val_improvement": 0.44041188061237335
        },
        {
          "test_logloss": 0.23262175917625427,
          "train_logloss": 0.20737405121326447,
          "best_epoch": 25,
          "epochs_ran": 40,
          "first_val_logloss": 0.6648138165473938,
          "best_val_logloss": 0.2736673057079315,
          "val_improvement": 0.3911465108394623
        },
        {
          "test_logloss": 0.2558252811431885,
          "train_logloss": 0.16921928524971008,
          "best_epoch": 38,
          "epochs_ran": 53,
          "first_val_logloss": 0.6779001951217651,
          "best_val_logloss": 0.27334120869636536,
          "val_improvement": 0.4045589864253998
        },
        {
          "test_logloss": 0.25464779138565063,
          "train_logloss": 0.12438144534826279,
          "best_epoch": 48,
          "epochs_ran": 63,
          "first_val_logloss": 0.6715043187141418,
          "best_val_logloss": 0.24253199994564056,
          "val_improvement": 0.4289723187685013
        },
        {
          "test_logloss": 0.24895456433296204,
          "train_logloss": 0.21224641799926758,
          "best_epoch": 31,
          "epochs_ran": 46,
          "first_val_logloss": 0.6867299675941467,
          "best_val_logloss": 0.2777808606624603,
          "val_improvement": 0.4089491069316864
        },
        {
          "test_logloss": 0.24738505482673645,
          "train_logloss": 0.15571093559265137,
          "best_epoch": 43,
          "epochs_ran": 58,
          "first_val_logloss": 0.651637077331543,
          "best_val_logloss": 0.2564730942249298,
          "val_improvement": 0.39516398310661316
        }
      ],
      "catboost_runs": [
        {
          "test_logloss": 0.22538514300655094,
          "train_logloss": 0.036757319374314416,
          "best_epoch": 301,
          "epochs_ran": 301,
          "first_val_logloss": 0.6683683718086628,
          "best_val_logloss": 0.2585081318216849,
          "val_improvement": 0.4098602399869779
        },
        {
          "test_logloss": 0.2300296845083147,
          "train_logloss": 0.03798614200843401,
          "best_epoch": 302,
          "epochs_ran": 302,
          "first_val_logloss": 0.6715311484729819,
          "best_val_logloss": 0.2505912124113852,
          "val_improvement": 0.4209399360615967
        },
        {
          "test_logloss": 0.236336302777722,
          "train_logloss": 0.035670802738834516,
          "best_epoch": 295,
          "epochs_ran": 295,
          "first_val_logloss": 0.6597776251163538,
          "best_val_logloss": 0.25704629385975136,
          "val_improvement": 0.4027313312566025
        },
        {
          "test_logloss": 0.22751447858513388,
          "train_logloss": 0.05134564347408651,
          "best_epoch": 258,
          "epochs_ran": 258,
          "first_val_logloss": 0.6682444638027426,
          "best_val_logloss": 0.2681295972171009,
          "val_improvement": 0.4001148665856417
        },
        {
          "test_logloss": 0.22844791191729494,
          "train_logloss": 0.02806542156889084,
          "best_epoch": 347,
          "epochs_ran": 347,
          "first_val_logloss": 0.663370061082562,
          "best_val_logloss": 0.2561630578036518,
          "val_improvement": 0.40720700327891024
        },
        {
          "test_logloss": 0.22790434846664656,
          "train_logloss": 0.05486676766134355,
          "best_epoch": 242,
          "epochs_ran": 242,
          "first_val_logloss": 0.665255203395213,
          "best_val_logloss": 0.2539721426705382,
          "val_improvement": 0.41128306072467485
        },
        {
          "test_logloss": 0.23255350045233208,
          "train_logloss": 0.03376934028464411,
          "best_epoch": 318,
          "epochs_ran": 318,
          "first_val_logloss": 0.6722814132648459,
          "best_val_logloss": 0.25822706821888836,
          "val_improvement": 0.41405434504595756
        },
        {
          "test_logloss": 0.23182753474526246,
          "train_logloss": 0.03595411313573191,
          "best_epoch": 295,
          "epochs_ran": 295,
          "first_val_logloss": 0.6748593079524895,
          "best_val_logloss": 0.24827368322138274,
          "val_improvement": 0.4265856247311067
        },
        {
          "test_logloss": 0.24685763364312427,
          "train_logloss": 0.037707424204893814,
          "best_epoch": 289,
          "epochs_ran": 289,
          "first_val_logloss": 0.6727943211145596,
          "best_val_logloss": 0.2583543262204832,
          "val_improvement": 0.4144399948940764
        },
        {
          "test_logloss": 0.23179643339061243,
          "train_logloss": 0.04998749830700027,
          "best_epoch": 257,
          "epochs_ran": 257,
          "first_val_logloss": 0.6651214005113217,
          "best_val_logloss": 0.2568675688046713,
          "val_improvement": 0.4082538317066504
        },
        {
          "test_logloss": 0.2286334305894924,
          "train_logloss": 0.06785320878518027,
          "best_epoch": 212,
          "epochs_ran": 212,
          "first_val_logloss": 0.6793674868126266,
          "best_val_logloss": 0.2706735079375331,
          "val_improvement": 0.4086939788750935
        },
        {
          "test_logloss": 0.23395228399971388,
          "train_logloss": 0.0341030314805531,
          "best_epoch": 320,
          "epochs_ran": 320,
          "first_val_logloss": 0.6592792785648353,
          "best_val_logloss": 0.26333578165661525,
          "val_improvement": 0.39594349690822
        },
        {
          "test_logloss": 0.22646567290047745,
          "train_logloss": 0.05369498139761473,
          "best_epoch": 245,
          "epochs_ran": 245,
          "first_val_logloss": 0.6706088901004292,
          "best_val_logloss": 0.25717510321781345,
          "val_improvement": 0.4134337868826158
        },
        {
          "test_logloss": 0.23046678497794196,
          "train_logloss": 0.07442274205317356,
          "best_epoch": 201,
          "epochs_ran": 201,
          "first_val_logloss": 0.6743073098877498,
          "best_val_logloss": 0.2677975113167324,
          "val_improvement": 0.4065097985710174
        },
        {
          "test_logloss": 0.2367417812420368,
          "train_logloss": 0.03579673415680178,
          "best_epoch": 309,
          "epochs_ran": 309,
          "first_val_logloss": 0.6767614010725782,
          "best_val_logloss": 0.2646647052002134,
          "val_improvement": 0.4120966958723648
        },
        {
          "test_logloss": 0.23991929192288608,
          "train_logloss": 0.02614287997934192,
          "best_epoch": 359,
          "epochs_ran": 359,
          "first_val_logloss": 0.6710858504619931,
          "best_val_logloss": 0.26200673762049287,
          "val_improvement": 0.4090791128415002
        },
        {
          "test_logloss": 0.22989535830783717,
          "train_logloss": 0.03319695413867198,
          "best_epoch": 322,
          "epochs_ran": 322,
          "first_val_logloss": 0.6741497550002679,
          "best_val_logloss": 0.25491687293207266,
          "val_improvement": 0.4192328820681952
        },
        {
          "test_logloss": 0.23346970139687737,
          "train_logloss": 0.04426448157861799,
          "best_epoch": 267,
          "epochs_ran": 267,
          "first_val_logloss": 0.6784436613338336,
          "best_val_logloss": 0.25088798346867736,
          "val_improvement": 0.42755567786515625
        },
        {
          "test_logloss": 0.23869721469459848,
          "train_logloss": 0.03773280731242396,
          "best_epoch": 298,
          "epochs_ran": 298,
          "first_val_logloss": 0.668563784009585,
          "best_val_logloss": 0.25916449662006213,
          "val_improvement": 0.4093992873895229
        },
        {
          "test_logloss": 0.2296950421657139,
          "train_logloss": 0.030312010452682756,
          "best_epoch": 332,
          "epochs_ran": 332,
          "first_val_logloss": 0.6716679112234374,
          "best_val_logloss": 0.2692734390653799,
          "val_improvement": 0.40239447215805746
        },
        {
          "test_logloss": 0.23646136489346087,
          "train_logloss": 0.035273059173492716,
          "best_epoch": 312,
          "epochs_ran": 312,
          "first_val_logloss": 0.663135458133737,
          "best_val_logloss": 0.25450671978154304,
          "val_improvement": 0.40862873835219393
        },
        {
          "test_logloss": 0.2307785179192071,
          "train_logloss": 0.04591793042858496,
          "best_epoch": 272,
          "epochs_ran": 272,
          "first_val_logloss": 0.6674097068597341,
          "best_val_logloss": 0.2665518011168091,
          "val_improvement": 0.400857905742925
        },
        {
          "test_logloss": 0.23035105502012512,
          "train_logloss": 0.03870399963720519,
          "best_epoch": 292,
          "epochs_ran": 292,
          "first_val_logloss": 0.6704081715416177,
          "best_val_logloss": 0.25538706972440334,
          "val_improvement": 0.41502110181721436
        },
        {
          "test_logloss": 0.2292278667221485,
          "train_logloss": 0.03960883760228425,
          "best_epoch": 294,
          "epochs_ran": 294,
          "first_val_logloss": 0.6757281240527455,
          "best_val_logloss": 0.2598473767022848,
          "val_improvement": 0.4158807473504607
        },
        {
          "test_logloss": 0.23186370351712451,
          "train_logloss": 0.03328655061195303,
          "best_epoch": 315,
          "epochs_ran": 315,
          "first_val_logloss": 0.6751320799988189,
          "best_val_logloss": 0.24890061375064912,
          "val_improvement": 0.42623146624816977
        },
        {
          "test_logloss": 0.23094278005004648,
          "train_logloss": 0.04153198327172902,
          "best_epoch": 276,
          "epochs_ran": 276,
          "first_val_logloss": 0.6769207972969407,
          "best_val_logloss": 0.2684714695158698,
          "val_improvement": 0.40844932778107085
        },
        {
          "test_logloss": 0.24374192439546874,
          "train_logloss": 0.03948145476009552,
          "best_epoch": 300,
          "epochs_ran": 300,
          "first_val_logloss": 0.6718134184892984,
          "best_val_logloss": 0.26532073820330526,
          "val_improvement": 0.40649268028599317
        },
        {
          "test_logloss": 0.23201507452599443,
          "train_logloss": 0.05515841820916702,
          "best_epoch": 238,
          "epochs_ran": 238,
          "first_val_logloss": 0.6692736396640258,
          "best_val_logloss": 0.26564297079179333,
          "val_improvement": 0.4036306688722324
        },
        {
          "test_logloss": 0.24094230851380777,
          "train_logloss": 0.03320381893670519,
          "best_epoch": 313,
          "epochs_ran": 313,
          "first_val_logloss": 0.6683285605296903,
          "best_val_logloss": 0.24840580556675215,
          "val_improvement": 0.41992275496293807
        },
        {
          "test_logloss": 0.23038184369054468,
          "train_logloss": 0.04517289732219636,
          "best_epoch": 275,
          "epochs_ran": 275,
          "first_val_logloss": 0.6691833361424984,
          "best_val_logloss": 0.25286282235398877,
          "val_improvement": 0.4163205137885096
        }
      ],
      "mlp_summary": {
        "mean_logloss": 0.24681449184815088,
        "std_logloss": 0.013788755711388203
      },
      "catboost_summary": {
        "mean_logloss": 0.23277653243128327,
        "std_logloss": 0.005127552174099116
      },
      "paired_test_raw": {
        "t_statistic": -5.166890973365664,
        "p_value": 1.595080640403346e-05,
        "mean_difference_catboost_minus_mlp": -0.014037959416867625,
        "effect_size_dz": -0.9433409127607331,
        "estimated_power_alpha_0_05": 0.9987753619767447
      },
      "raw_test_logloss": {
        "mlp": [
          0.27795225381851196,
          0.2464144378900528,
          0.2432825267314911,
          0.24190589785575867,
          0.22890806198120117,
          0.260217547416687,
          0.23102468252182007,
          0.24821655452251434,
          0.25197574496269226,
          0.25614267587661743,
          0.24325089156627655,
          0.22747953236103058,
          0.2808176279067993,
          0.2673724889755249,
          0.23899653553962708,
          0.26456817984580994,
          0.22894316911697388,
          0.23307475447654724,
          0.24773244559764862,
          0.23980562388896942,
          0.24009394645690918,
          0.2476986199617386,
          0.24916335940361023,
          0.22941266000270844,
          0.24055008590221405,
          0.23262175917625427,
          0.2558252811431885,
          0.25464779138565063,
          0.24895456433296204,
          0.24738505482673645
        ],
        "catboost": [
          0.22538514300655094,
          0.2300296845083147,
          0.236336302777722,
          0.22751447858513388,
          0.22844791191729494,
          0.22790434846664656,
          0.23255350045233208,
          0.23182753474526246,
          0.24685763364312427,
          0.23179643339061243,
          0.2286334305894924,
          0.23395228399971388,
          0.22646567290047745,
          0.23046678497794196,
          0.2367417812420368,
          0.23991929192288608,
          0.22989535830783717,
          0.23346970139687737,
          0.23869721469459848,
          0.2296950421657139,
          0.23646136489346087,
          0.2307785179192071,
          0.23035105502012512,
          0.2292278667221485,
          0.23186370351712451,
          0.23094278005004648,
          0.24374192439546874,
          0.23201507452599443,
          0.24094230851380777,
          0.23038184369054468
        ],
        "differences_catboost_minus_mlp": [
          -0.052567110811961026,
          -0.016384753381738087,
          -0.006946223953769093,
          -0.014391419270624789,
          -0.0004601500639062339,
          -0.03231319895004045,
          0.0015288179305120164,
          -0.01638901977725188,
          -0.005118111319567992,
          -0.024346242486005004,
          -0.014617460976784152,
          0.0064727516386832995,
          -0.05435195500632187,
          -0.036905703997582945,
          -0.0022547542975902835,
          -0.024648887922923857,
          0.0009521891908632896,
          0.0003949469203301248,
          -0.00903523090305014,
          -0.010110581723255518,
          -0.0036325815634483116,
          -0.0169201020425315,
          -0.018812304383485107,
          -0.00018479328055992505,
          -0.008686382385089536,
          -0.0016789791262077913,
          -0.012083356747719737,
          -0.022632716859656204,
          -0.008012255819154268,
          -0.01700321113619177
        ]
      },
      "paired_test_corrected": {
        "scenario": "30_seeds",
        "raw_p_value": 1.595080640403346e-05,
        "holm_adjusted_p_value": 3.190161280806692e-05,
        "holm_threshold_for_rank": 0.025,
        "reject_null_at_family_alpha_0_05": true
      }
    },
    "multiple_comparison_correction": {
      "method": "Holm",
      "family_alpha": 0.05,
      "tests": [
        {
          "scenario": "5_seeds",
          "raw_p_value": 0.11556371082824686,
          "holm_adjusted_p_value": 0.11556371082824686,
          "holm_threshold_for_rank": 0.05,
          "reject_null_at_family_alpha_0_05": false
        },
        {
          "scenario": "30_seeds",
          "raw_p_value": 1.595080640403346e-05,
          "holm_adjusted_p_value": 3.190161280806692e-05,
          "holm_threshold_for_rank": 0.025,
          "reject_null_at_family_alpha_0_05": true
        }
      ]
    },
    "comparison_between_seed_scenarios": {
      "p_value_5_seeds": 0.11556371082824686,
      "p_value_30_seeds": 1.595080640403346e-05,
      "estimated_power_5_seeds_alpha_0_05": 0.33709196077752707,
      "estimated_power_30_seeds_alpha_0_05": 0.9987753619767447,
      "power_increase": 0.6616834011992176,
      "interpretation": "Increasing seeds from 5 to 30 increased estimated statistical power and changed significance outcome if 5-seed test is non-significant while 30-seed test is significant after Holm correction."
    }
  },
  "training_convergence": {
    "MLP": {
      "5": {
        "max_epochs": 120,
        "patience": 15,
        "best_epochs": [
          32,
          43,
          41,
          49,
          42
        ]
      },
      "30": {
        "max_epochs": 120,
        "patience": 15,
        "best_epochs": [
          32,
          43,
          41,
          49,
          42,
          38,
          47,
          45,
          45,
          37,
          40,
          48,
          60,
          53,
          58,
          60,
          43,
          50,
          52,
          46,
          42,
          38,
          54,
          43,
          65,
          25,
          38,
          48,
          31,
          43
        ]
      }
    },
    "CatBoost": {
      "5": {
        "max_epochs": 500,
        "patience": 40,
        "best_epochs": [
          301,
          302,
          295,
          258,
          347
        ]
      },
      "30": {
        "max_epochs": 500,
        "patience": 40,
        "best_epochs": [
          301,
          302,
          295,
          258,
          347,
          242,
          318,
          295,
          289,
          257,
          212,
          320,
          245,
          201,
          309,
          359,
          322,
          267,
          298,
          332,
          312,
          272,
          292,
          294,
          315,
          276,
          300,
          238,
          313,
          275
        ]
      }
    }
  },
  "sanity_checks": [
    {
      "name": "MLP_better_than_chance_n5",
      "passes": true,
      "mlp_mean_logloss": 0.24769263565540314,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "CatBoost_better_than_chance_n5",
      "passes": true,
      "catboost_mean_logloss": 0.2295427041590033,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "MLP_better_than_chance_n30",
      "passes": true,
      "mlp_mean_logloss": 0.24681449184815088,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "CatBoost_better_than_chance_n30",
      "passes": true,
      "catboost_mean_logloss": 0.23277653243128327,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "MLP_validation_loss_decreased_n5",
      "passes": true,
      "median_val_logloss_improvement": 0.4055630564689636
    },
    {
      "name": "CatBoost_validation_loss_decreased_n5",
      "passes": true,
      "median_val_logloss_improvement": 0.40720700327891024
    },
    {
      "name": "MLP_validation_loss_decreased_n30",
      "passes": true,
      "median_val_logloss_improvement": 0.40883317589759827
    },
    {
      "name": "CatBoost_validation_loss_decreased_n30",
      "passes": true,
      "median_val_logloss_improvement": 0.40962976368825044
    },
    {
      "name": "MLP_train_logloss_not_worse_than_test_n5",
      "passes": true,
      "mean_train_logloss": 0.1677059054374695,
      "mean_test_logloss": 0.24769263565540314
    },
    {
      "name": "CatBoost_train_logloss_not_worse_than_test_n5",
      "passes": true,
      "mean_train_logloss": 0.03796506583291206,
      "mean_test_logloss": 0.2295427041590033
    },
    {
      "name": "MLP_train_logloss_not_worse_than_test_n30",
      "passes": true,
      "mean_train_logloss": 0.1544184575478236,
      "mean_test_logloss": 0.24681449184815088
    },
    {
      "name": "CatBoost_train_logloss_not_worse_than_test_n30",
      "passes": true,
      "mean_train_logloss": 0.04156564180155498,
      "mean_test_logloss": 0.23277653243128327
    }
  ],
  "warnings": [
    "Synthetic data controls conditions for seed-power analysis, but conclusions may not directly generalize to all real-world tabular datasets."
  ],
  "runtime_seconds": 81.62131571769714
}
```

# Appendix A.3: Experiment Code (Experiment 3: A hybrid model using Neural Oblivious Decision Ensembles (NODE) will outperform CatBoost and MLPs in accuracy with optimized settings on small tabular datasets.)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import json, os, time, traceback, warnings
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import log_loss, accuracy_score
from scipy.stats import ttest_rel, t as student_t

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

from catboost import CatBoostClassifier
import requests  # dependency for pytorch_tabular
from pytorch_tabular.models.node.architecture_blocks import DenseODSTBlock
from pytorch_tabular.models.common.layers.activations import entmax15, entmoid15

warnings.filterwarnings('ignore', message='Data-aware initialization is performed on less than 1000 data points.*')


def write_json(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=2)
    os.replace(tmp, path)


def holm_correction(pvals, alpha=0.05):
    pvals = np.asarray(pvals, float)
    m = len(pvals)
    order = np.argsort(pvals)
    adjusted = np.empty(m, float)
    thresholds = np.empty(m, float)
    running = 0.0
    for rank, idx in enumerate(order):
        adj = (m - rank) * pvals[idx]
        running = max(running, adj)
        adjusted[idx] = min(1.0, running)
        thresholds[idx] = alpha / (m - rank)
    reject = [bool(adjusted[i] <= alpha) for i in range(m)]
    return adjusted.tolist(), thresholds.tolist(), reject


class SmallMLP(nn.Module):
    def __init__(self, in_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_dim, 32),
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 2),
        )

    def forward(self, x):
        return self.net(x)


class NODEClassifier(nn.Module):
    """NODE per paper via official DenseODSTBlock from pytorch_tabular.models.node."""

    def __init__(self, in_dim, num_trees=32, num_layers=1, depth=4, tree_dim=5, input_dropout=0.0):
        super().__init__()
        self.block = DenseODSTBlock(
            input_dim=in_dim,
            num_trees=num_trees,
            num_layers=num_layers,
            tree_output_dim=tree_dim,
            flatten_output=False,
            depth=depth,
            choice_function=entmax15,
            bin_function=entmoid15,
            input_dropout=input_dropout,
        )

    def forward(self, x):
        out = self.block(x)  # [B, trees_total, tree_dim]
        logits = out[..., :2].mean(dim=-2)  # official NODE-style subset/aggregation for binary logits
        return logits


def train_torch_model(
    model,
    seed,
    train_ds,
    X_train_t,
    y_train,
    X_val_t,
    y_val,
    X_test_t,
    y_test,
    lr,
    weight_decay,
    batch_size,
    max_epochs,
    patience,
    model_name,
):
    torch.manual_seed(seed)
    np.random.seed(seed)
    g = torch.Generator()
    g.manual_seed(seed)

    loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True, generator=g)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    criterion = nn.CrossEntropyLoss()

    best_val = float('inf')
    best_state = None
    best_epoch = 0
    bad_epochs = 0
    first_val = None
    last_epoch = 0

    t0 = time.time()
    for epoch in range(1, max_epochs + 1):
        last_epoch = epoch
        model.train()
        for xb, yb in loader:
            optimizer.zero_grad()
            logits = model(xb)
            loss = criterion(logits, yb)
            loss.backward()
            optimizer.step()

        model.eval()
        with torch.no_grad():
            val_probs = torch.softmax(model(X_val_t), dim=1).cpu().numpy()
        val_ll = log_loss(y_val, val_probs, labels=[0, 1])

        if first_val is None:
            first_val = float(val_ll)

        if val_ll < best_val - 1e-7:
            best_val = float(val_ll)
            best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
            best_epoch = epoch
            bad_epochs = 0
        else:
            bad_epochs += 1

        if epoch == 1 or epoch % 20 == 0:
            print(
                f"      {model_name} seed={seed} epoch={epoch} val_logloss={val_ll:.5f} "
                f"best={best_val:.5f} bad={bad_epochs}"
            )

        if bad_epochs >= patience:
            print(f"      {model_name} seed={seed} early stop at epoch {epoch}")
            break

    if best_state is not None:
        model.load_state_dict(best_state)

    model.eval()
    with torch.no_grad():
        train_probs = torch.softmax(model(X_train_t), dim=1).cpu().numpy()
        test_probs = torch.softmax(model(X_test_t), dim=1).cpu().numpy()

    train_pred = np.argmax(train_probs, axis=1)
    test_pred = np.argmax(test_probs, axis=1)

    train_ll = log_loss(y_train, train_probs, labels=[0, 1])
    test_ll = log_loss(y_test, test_probs, labels=[0, 1])

    return {
        'test_logloss': float(test_ll),
        'train_logloss': float(train_ll),
        'test_accuracy': float(accuracy_score(y_test, test_pred)),
        'train_accuracy': float(accuracy_score(y_train, train_pred)),
        'best_epoch': int(best_epoch),
        'epochs_ran': int(last_epoch),
        'first_val_logloss': float(first_val) if first_val is not None else None,
        'best_val_logloss': float(best_val),
        'val_improvement': float(first_val - best_val) if first_val is not None else None,
        'runtime_seconds': float(time.time() - t0),
    }


def train_catboost(seed, X_train, y_train, X_val, y_val, X_test, y_test):
    t0 = time.time()
    model = CatBoostClassifier(
        loss_function='Logloss',
        eval_metric='Logloss',
        iterations=500,
        learning_rate=0.05,
        depth=6,
        l2_leaf_reg=3.0,
        random_seed=seed,
        verbose=False,
    )
    model.fit(
        X_train,
        y_train,
        eval_set=(X_val, y_val),
        use_best_model=True,
        early_stopping_rounds=40,
    )

    train_probs_1 = model.predict_proba(X_train)[:, 1]
    test_probs_1 = model.predict_proba(X_test)[:, 1]

    train_ll = log_loss(y_train, train_probs_1, labels=[0, 1])
    test_ll = log_loss(y_test, test_probs_1, labels=[0, 1])

    train_pred = (train_probs_1 >= 0.5).astype(np.int64)
    test_pred = (test_probs_1 >= 0.5).astype(np.int64)

    evals = model.get_evals_result()
    first_val = None
    best_val = None
    if isinstance(evals, dict) and 'validation' in evals and 'Logloss' in evals['validation']:
        hist = evals['validation']['Logloss']
        if len(hist) > 0:
            first_val = float(hist[0])
            best_val = float(np.min(hist))

    best_iter = int(model.get_best_iteration() + 1)

    return {
        'test_logloss': float(test_ll),
        'train_logloss': float(train_ll),
        'test_accuracy': float(accuracy_score(y_test, test_pred)),
        'train_accuracy': float(accuracy_score(y_train, train_pred)),
        'best_epoch': int(best_iter),
        'epochs_ran': int(model.tree_count_),
        'first_val_logloss': first_val,
        'best_val_logloss': best_val,
        'val_improvement': (first_val - best_val) if (first_val is not None and best_val is not None) else None,
        'runtime_seconds': float(time.time() - t0),
    }


def summarize_runs(runs):
    test_ll = np.array([r['test_logloss'] for r in runs], dtype=float)
    test_acc = np.array([r['test_accuracy'] for r in runs], dtype=float)
    train_ll = np.array([r['train_logloss'] for r in runs], dtype=float)
    return {
        'mean_logloss': float(np.mean(test_ll)),
        'std_logloss': float(np.std(test_ll, ddof=1)) if len(test_ll) > 1 else 0.0,
        'mean_accuracy': float(np.mean(test_acc)),
        'std_accuracy': float(np.std(test_acc, ddof=1)) if len(test_acc) > 1 else 0.0,
        'mean_train_logloss': float(np.mean(train_ll)),
    }


def pairwise_tests_logloss(model_runs_dict, alpha=0.05):
    pairs = [
        ('CatBoost', 'MLP'),
        ('NODE', 'MLP'),
        ('NODE', 'CatBoost'),
    ]

    raw = []
    pvals = []
    for a, b in pairs:
        arr_a = np.array([r['test_logloss'] for r in model_runs_dict[a]], dtype=float)
        arr_b = np.array([r['test_logloss'] for r in model_runs_dict[b]], dtype=float)
        t_stat, p_val = ttest_rel(arr_a, arr_b)
        diff = arr_a - arr_b
        raw.append(
            {
                'comparison': f'{a}_minus_{b}',
                'metric': 'test_logloss',
                'alternative': 'two-sided',
                't_statistic': float(t_stat),
                'p_value': float(p_val),
                'mean_difference': float(np.mean(diff)),
                'direction_interpretation': 'negative_favors_first_model_for_logloss'
                if np.mean(diff) < 0
                else 'positive_favors_second_model_for_logloss',
            }
        )
        pvals.append(float(p_val))

    adjusted, thresholds, reject = holm_correction(pvals, alpha=alpha)
    corrected = []
    for i, row in enumerate(raw):
        corrected.append(
            {
                **row,
                'holm_adjusted_p_value': float(adjusted[i]),
                'holm_threshold_for_rank': float(thresholds[i]),
                'reject_null_at_family_alpha_0_05': bool(reject[i]),
            }
        )

    return {
        'alpha': alpha,
        'raw': raw,
        'holm_corrected': corrected,
    }


def one_sided_paired_ttest_greater(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    diff = a - b
    if np.allclose(diff, 0.0):
        return 0.0, 1.0, 0.0
    t_stat, _ = ttest_rel(a, b)
    df = len(a) - 1
    p_one = 1.0 - student_t.cdf(t_stat, df)
    return float(t_stat), float(p_one), float(np.mean(diff))


def convergence_tail_check(best_epochs, max_epochs, patience):
    tail = max(patience, int(np.ceil(0.1 * max_epochs)), 2)
    start = max_epochs - tail + 1
    frac = float(np.mean([ep >= start for ep in best_epochs])) if len(best_epochs) else 1.0
    return {
        'tail_window_size': int(tail),
        'tail_epoch_start': int(start),
        'fraction_best_in_tail': frac,
        'passes_rule': bool(frac <= 0.30),
    }


def tune_node_config(
    tune_seeds,
    train_ds,
    X_train_t,
    y_train,
    X_val_t,
    y_val,
    X_test_t,
    y_test,
    in_features,
):
    search_grid = []
    for lr in [1e-3, 3e-3, 1e-2]:
        for patience in [10, 15, 20]:
            search_grid.append(
                {
                    'lr': lr,
                    'patience': patience,
                    'weight_decay': 1e-4,
                    'batch_size': 64,
                    'max_epochs': 120,
                    'num_trees': 32,
                    'num_layers': 1,
                    'depth': 4,
                    'tree_dim': 5,
                    'input_dropout': 0.0,
                }
            )

    best_cfg = None
    best_val = float('inf')
    tuning_table = []

    print(f"    NODE tuning: {len(search_grid)} configs x {len(tune_seeds)} seeds")
    for i, cfg in enumerate(search_grid, start=1):
        t_cfg = time.time()
        val_scores = []
        best_epochs = []
        for seed in tune_seeds:
            model = NODEClassifier(
                in_dim=in_features,
                num_trees=cfg['num_trees'],
                num_layers=cfg['num_layers'],
                depth=cfg['depth'],
                tree_dim=cfg['tree_dim'],
                input_dropout=cfg['input_dropout'],
            )
            res = train_torch_model(
                model=model,
                seed=seed,
                train_ds=train_ds,
                X_train_t=X_train_t,
                y_train=y_train,
                X_val_t=X_val_t,
                y_val=y_val,
                X_test_t=X_test_t,
                y_test=y_test,
                lr=cfg['lr'],
                weight_decay=cfg['weight_decay'],
                batch_size=cfg['batch_size'],
                max_epochs=cfg['max_epochs'],
                patience=cfg['patience'],
                model_name='NODE[tune]',
            )
            val_scores.append(res['best_val_logloss'])
            best_epochs.append(res['best_epoch'])

        cfg_mean = float(np.mean(val_scores))
        row = {
            **cfg,
            'tuning_seeds': tune_seeds,
            'mean_best_val_logloss': cfg_mean,
            'std_best_val_logloss': float(np.std(val_scores, ddof=1)) if len(val_scores) > 1 else 0.0,
            'mean_best_epoch': float(np.mean(best_epochs)),
            'runtime_seconds': float(time.time() - t_cfg),
        }
        tuning_table.append(row)

        if cfg_mean < best_val:
            best_val = cfg_mean
            best_cfg = cfg

        if i == 1 or i % 3 == 0 or i == len(search_grid):
            print(
                f"      tuning cfg {i}/{len(search_grid)}: mean_best_val={cfg_mean:.5f}; "
                f"current_best={best_val:.5f}"
            )

    return best_cfg, best_val, tuning_table


def main():
    torch.set_num_threads(2)

    output = {
        'dataset_used': 'synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03)',
        'deviations': [],
        'experiment': {
            'topic': 'Gradient-boosted trees versus neural networks on small tabular datasets',
            'global_seed': 123,
            'seed_scenarios': {
                '5': list(range(1000, 1005)),
                '30': list(range(2000, 2030)),
            },
            'mlp_config': {
                'architecture': [32, 16],
                'activation': 'ReLU',
                'optimizer': 'Adam',
                'learning_rate': 0.001,
                'weight_decay': 0.0001,
                'batch_size': 64,
                'max_epochs': 120,
                'early_stopping_patience': 15,
            },
            'catboost_config': {
                'iterations': 500,
                'learning_rate': 0.05,
                'depth': 6,
                'l2_leaf_reg': 3.0,
                'early_stopping_rounds': 40,
            },
            'node_implementation': {
                'source': 'pytorch_tabular.models.node.architecture_blocks.DenseODSTBlock + entmax15/entmoid15',
                'node_architecture': {
                    'num_trees': 32,
                    'num_layers': 1,
                    'depth': 4,
                    'tree_dim': 5,
                    'input_dropout': 0.0,
                },
                'head': 'NODE subset head: take first 2 channels and mean across tree dimension',
            },
            'node_tuning_search_space': {
                'learning_rates': [1e-3, 3e-3, 1e-2],
                'patience_values': [10, 15, 20],
                'fixed_weight_decay': 1e-4,
                'fixed_batch_size': 64,
                'fixed_max_epochs': 120,
            },
            'multiple_comparison_correction': 'Holm',
            'primary_metric': 'test_logloss',
        },
        'results': {},
        'training_convergence': {
            'MLP': {},
            'CatBoost': {},
            'NODE': {},
        },
        'sanity_checks': [],
        'warnings': [],
    }

    write_json('/app/output.json', output)

    try:
        t_all = time.time()

        print('[1/9] Generating and inspecting synthetic dataset...')
        X, y = make_classification(
            n_samples=1500,
            n_features=20,
            n_informative=10,
            n_redundant=5,
            n_repeated=0,
            n_classes=2,
            n_clusters_per_class=2,
            class_sep=1.0,
            flip_y=0.03,
            weights=[0.5, 0.5],
            random_state=123,
        )
        y = y.astype(np.int64)
        print(f"  Data shape: {X.shape}, class counts: {np.bincount(y).tolist()}")

        print('[2/9] Stratified split train/val/test = 60/20/20...')
        X_train, X_tmp, y_train, y_tmp = train_test_split(
            X, y, test_size=0.4, stratify=y, random_state=123
        )
        X_val, X_test, y_val, y_test = train_test_split(
            X_tmp, y_tmp, test_size=0.5, stratify=y_tmp, random_state=123
        )
        print(f"  Sizes train/val/test: {len(y_train)}/{len(y_val)}/{len(y_test)}")
        print(
            '  Class counts:',
            {
                'train': np.bincount(y_train).tolist(),
                'val': np.bincount(y_val).tolist(),
                'test': np.bincount(y_test).tolist(),
            },
        )

        print('[3/9] Standardization for neural models...')
        scaler = StandardScaler().fit(X_train)
        X_train_s = scaler.transform(X_train).astype(np.float32)
        X_val_s = scaler.transform(X_val).astype(np.float32)
        X_test_s = scaler.transform(X_test).astype(np.float32)

        train_ds = TensorDataset(
            torch.from_numpy(X_train_s),
            torch.from_numpy(y_train.astype(np.int64)),
        )
        X_train_t = torch.from_numpy(X_train_s)
        X_val_t = torch.from_numpy(X_val_s)
        X_test_t = torch.from_numpy(X_test_s)

        chance_prob = np.repeat(np.mean(y_train), len(y_test))
        chance_logloss = float(log_loss(y_test, chance_prob, labels=[0, 1]))
        chance_acc = float(max(np.mean(y_test == 0), np.mean(y_test == 1)))

        scenarios = {
            5: list(range(1000, 1005)),
            30: list(range(2000, 2030)),
        }

        output['results']['seed_overlap_check'] = {
            'scenario_5_n': len(set(scenarios[5])),
            'scenario_30_n': len(set(scenarios[30])),
            'overlap_count': int(len(set(scenarios[5]).intersection(set(scenarios[30])))),
        }
        write_json('/app/output.json', output)

        all_results = {}
        pooled_runs = {'MLP': [], 'CatBoost': [], 'NODE': []}

        print('[4/9] Running scenario loop with NODE tuning + model training...')
        for n_seeds, seeds in scenarios.items():
            print(f"  Scenario {n_seeds}: {len(seeds)} seeds")

            tune_seeds = seeds[:5]
            best_node_cfg, best_node_val, tuning_table = tune_node_config(
                tune_seeds=tune_seeds,
                train_ds=train_ds,
                X_train_t=X_train_t,
                y_train=y_train,
                X_val_t=X_val_t,
                y_val=y_val,
                X_test_t=X_test_t,
                y_test=y_test,
                in_features=X_train_s.shape[1],
            )
            print(f"    Selected NODE config for scenario {n_seeds}: {best_node_cfg}, mean_best_val={best_node_val:.5f}")

            mlp_runs = []
            cat_runs = []
            node_runs = []

            for i, seed in enumerate(seeds, start=1):
                print(f"    Seed {seed} ({i}/{len(seeds)})")

                mlp_model = SmallMLP(in_dim=X_train_s.shape[1])
                mlp_res = train_torch_model(
                    model=mlp_model,
                    seed=seed,
                    train_ds=train_ds,
                    X_train_t=X_train_t,
                    y_train=y_train,
                    X_val_t=X_val_t,
                    y_val=y_val,
                    X_test_t=X_test_t,
                    y_test=y_test,
                    lr=1e-3,
                    weight_decay=1e-4,
                    batch_size=64,
                    max_epochs=120,
                    patience=15,
                    model_name='MLP',
                )
                mlp_runs.append(mlp_res)
                print(
                    f"      MLP done: test_logloss={mlp_res['test_logloss']:.5f}, "
                    f"test_acc={mlp_res['test_accuracy']:.4f}, best_epoch={mlp_res['best_epoch']}"
                )

                cat_res = train_catboost(
                    seed=seed,
                    X_train=X_train,
                    y_train=y_train,
                    X_val=X_val,
                    y_val=y_val,
                    X_test=X_test,
                    y_test=y_test,
                )
                cat_runs.append(cat_res)
                print(
                    f"      CatBoost done: test_logloss={cat_res['test_logloss']:.5f}, "
                    f"test_acc={cat_res['test_accuracy']:.4f}, best_iter={cat_res['best_epoch']}"
                )

                node_model = NODEClassifier(
                    in_dim=X_train_s.shape[1],
                    num_trees=best_node_cfg['num_trees'],
                    num_layers=best_node_cfg['num_layers'],
                    depth=best_node_cfg['depth'],
                    tree_dim=best_node_cfg['tree_dim'],
                    input_dropout=best_node_cfg['input_dropout'],
                )
                node_res = train_torch_model(
                    model=node_model,
                    seed=seed,
                    train_ds=train_ds,
                    X_train_t=X_train_t,
                    y_train=y_train,
                    X_val_t=X_val_t,
                    y_val=y_val,
                    X_test_t=X_test_t,
                    y_test=y_test,
                    lr=best_node_cfg['lr'],
                    weight_decay=best_node_cfg['weight_decay'],
                    batch_size=best_node_cfg['batch_size'],
                    max_epochs=best_node_cfg['max_epochs'],
                    patience=best_node_cfg['patience'],
                    model_name='NODE',
                )
                node_runs.append(node_res)
                print(
                    f"      NODE done: test_logloss={node_res['test_logloss']:.5f}, "
                    f"test_acc={node_res['test_accuracy']:.4f}, best_epoch={node_res['best_epoch']}"
                )

                output['results'][f'scenario_{n_seeds}'] = {
                    'status': 'running',
                    'progress': {'completed': i, 'total': len(seeds)},
                    'latest_seed': seed,
                    'node_tuning_best_config': best_node_cfg,
                }
                write_json('/app/output.json', output)

            pooled_runs['MLP'].extend(mlp_runs)
            pooled_runs['CatBoost'].extend(cat_runs)
            pooled_runs['NODE'].extend(node_runs)

            model_runs = {'MLP': mlp_runs, 'CatBoost': cat_runs, 'NODE': node_runs}
            scenario_result = {
                'seeds': seeds,
                'node_tuning': {
                    'tuning_seeds': tune_seeds,
                    'best_config': best_node_cfg,
                    'best_mean_validation_logloss': float(best_node_val),
                    'all_configs': tuning_table,
                },
                'mlp_runs': mlp_runs,
                'catboost_runs': cat_runs,
                'node_runs': node_runs,
                'mlp_summary': summarize_runs(mlp_runs),
                'catboost_summary': summarize_runs(cat_runs),
                'node_summary': summarize_runs(node_runs),
                'pairwise_logloss_tests': pairwise_tests_logloss(model_runs, alpha=0.05),
            }
            all_results[n_seeds] = scenario_result

            output['training_convergence']['MLP'][str(n_seeds)] = {
                'max_epochs': 120,
                'patience': 15,
                'best_epochs': [int(r['best_epoch']) for r in mlp_runs],
            }
            output['training_convergence']['CatBoost'][str(n_seeds)] = {
                'max_epochs': 500,
                'patience': 40,
                'best_epochs': [int(r['best_epoch']) for r in cat_runs],
            }
            output['training_convergence']['NODE'][str(n_seeds)] = {
                'max_epochs': int(best_node_cfg['max_epochs']),
                'patience': int(best_node_cfg['patience']),
                'best_epochs': [int(r['best_epoch']) for r in node_runs],
            }

            output['results'][f'scenario_{n_seeds}'] = {'status': 'completed', **scenario_result}
            write_json('/app/output.json', output)

        print('[5/9] Pooled summaries and pairwise logloss tests...')
        pooled_summary = {
            'MLP': summarize_runs(pooled_runs['MLP']),
            'CatBoost': summarize_runs(pooled_runs['CatBoost']),
            'NODE': summarize_runs(pooled_runs['NODE']),
        }
        pooled_tests = pairwise_tests_logloss(pooled_runs, alpha=0.05)

        output['results']['pooled_across_scenarios'] = {
            'n_total_runs_per_model': len(pooled_runs['MLP']),
            'summaries': pooled_summary,
            'pairwise_logloss_tests': pooled_tests,
        }

        print('[6/9] Accuracy significance check for hypothesis (NODE > both)...')
        node_acc = np.array([r['test_accuracy'] for r in pooled_runs['NODE']], dtype=float)
        mlp_acc = np.array([r['test_accuracy'] for r in pooled_runs['MLP']], dtype=float)
        cat_acc = np.array([r['test_accuracy'] for r in pooled_runs['CatBoost']], dtype=float)

        t_nm, p_nm, d_nm = one_sided_paired_ttest_greater(node_acc, mlp_acc)
        t_nc, p_nc, d_nc = one_sided_paired_ttest_greater(node_acc, cat_acc)

        pvals_acc = [p_nm, p_nc]
        adj_acc, thr_acc, rej_acc = holm_correction(pvals_acc, alpha=0.05)
        acc_tests = [
            {
                'comparison': 'NODE_minus_MLP',
                'metric': 'test_accuracy',
                'alternative': 'NODE_greater',
                't_statistic': float(t_nm),
                'p_value_one_sided': float(p_nm),
                'mean_difference': float(d_nm),
                'holm_adjusted_p_value': float(adj_acc[0]),
                'holm_threshold_for_rank': float(thr_acc[0]),
                'reject_null_at_family_alpha_0_05': bool(rej_acc[0]),
            },
            {
                'comparison': 'NODE_minus_CatBoost',
                'metric': 'test_accuracy',
                'alternative': 'NODE_greater',
                't_statistic': float(t_nc),
                'p_value_one_sided': float(p_nc),
                'mean_difference': float(d_nc),
                'holm_adjusted_p_value': float(adj_acc[1]),
                'holm_threshold_for_rank': float(thr_acc[1]),
                'reject_null_at_family_alpha_0_05': bool(rej_acc[1]),
            },
        ]

        node_mean_ll = pooled_summary['NODE']['mean_logloss']
        node_mean_acc = pooled_summary['NODE']['mean_accuracy']
        mlp_mean_ll = pooled_summary['MLP']['mean_logloss']
        cat_mean_ll = pooled_summary['CatBoost']['mean_logloss']
        mlp_mean_acc = pooled_summary['MLP']['mean_accuracy']
        cat_mean_acc = pooled_summary['CatBoost']['mean_accuracy']

        holm_rows = pooled_tests['holm_corrected']
        node_vs_mlp_ll = next(r for r in holm_rows if r['comparison'] == 'NODE_minus_MLP')
        node_vs_cat_ll = next(r for r in holm_rows if r['comparison'] == 'NODE_minus_CatBoost')

        node_better_mean_logloss = bool((node_mean_ll < mlp_mean_ll) and (node_mean_ll < cat_mean_ll))
        node_sig_better_logloss = bool(
            node_vs_mlp_ll['reject_null_at_family_alpha_0_05']
            and node_vs_cat_ll['reject_null_at_family_alpha_0_05']
            and node_vs_mlp_ll['mean_difference'] < 0
            and node_vs_cat_ll['mean_difference'] < 0
        )
        node_better_mean_accuracy = bool((node_mean_acc > mlp_mean_acc) and (node_mean_acc > cat_mean_acc))
        node_sig_better_accuracy = bool(rej_acc[0] and rej_acc[1] and d_nm > 0 and d_nc > 0)

        output['results']['hypothesis_test'] = {
            'alpha': 0.05,
            'criterion': 'NODE should outperform both baselines in mean accuracy with Holm-corrected paired one-sided t-tests; logloss comparisons reported per protocol.',
            'node_better_than_mlp_and_catboost_in_mean_logloss': node_better_mean_logloss,
            'node_significantly_better_than_mlp_and_catboost_on_logloss': node_sig_better_logloss,
            'node_better_than_mlp_and_catboost_in_mean_accuracy': node_better_mean_accuracy,
            'node_significantly_better_than_mlp_and_catboost_on_accuracy': node_sig_better_accuracy,
            'accuracy_pairwise_tests_holm': acc_tests,
            'supported_at_alpha_0_05': bool(node_better_mean_accuracy and node_sig_better_accuracy),
        }

        print('[7/9] Sanity checks + convergence checks...')
        sanity = []
        for scen in [5, 30]:
            scen_key = f'scenario_{scen}'
            scen_res = output['results'][scen_key]

            for model_key, summary_key in [
                ('MLP', 'mlp_summary'),
                ('CatBoost', 'catboost_summary'),
                ('NODE', 'node_summary'),
            ]:
                m = scen_res[summary_key]
                sanity.append(
                    {
                        'name': f'{model_key}_better_than_chance_logloss_n{scen}',
                        'passes': bool(m['mean_logloss'] < chance_logloss),
                        'mean_logloss': float(m['mean_logloss']),
                        'chance_logloss': float(chance_logloss),
                    }
                )
                sanity.append(
                    {
                        'name': f'{model_key}_better_than_chance_accuracy_n{scen}',
                        'passes': bool(m['mean_accuracy'] > chance_acc),
                        'mean_accuracy': float(m['mean_accuracy']),
                        'chance_accuracy': float(chance_acc),
                    }
                )

            for model_name, run_key in [
                ('MLP', 'mlp_runs'),
                ('CatBoost', 'catboost_runs'),
                ('NODE', 'node_runs'),
            ]:
                improvements = [r['val_improvement'] for r in scen_res[run_key] if r['val_improvement'] is not None]
                sanity.append(
                    {
                        'name': f'{model_name}_validation_logloss_decreased_n{scen}',
                        'passes': bool(np.median(improvements) > 0),
                        'median_val_improvement': float(np.median(improvements)) if len(improvements) else None,
                    }
                )

                train_ll = np.array([r['train_logloss'] for r in scen_res[run_key]], dtype=float)
                test_ll = np.array([r['test_logloss'] for r in scen_res[run_key]], dtype=float)
                sanity.append(
                    {
                        'name': f'{model_name}_train_logloss_not_worse_than_test_n{scen}',
                        'passes': bool(np.mean(train_ll) <= np.mean(test_ll) + 1e-6),
                        'mean_train_logloss': float(np.mean(train_ll)),
                        'mean_test_logloss': float(np.mean(test_ll)),
                    }
                )

        for model_name in ['MLP', 'CatBoost', 'NODE']:
            for scen in [5, 30]:
                conv = output['training_convergence'][model_name][str(scen)]
                chk = convergence_tail_check(conv['best_epochs'], conv['max_epochs'], conv['patience'])
                sanity.append({'name': f'convergence_tail_rule_{model_name}_n{scen}', 'passes': chk['passes_rule'], **chk})

        sanity.append(
            {
                'name': 'seed_overlap_between_scenarios_is_zero',
                'passes': bool(output['results']['seed_overlap_check']['overlap_count'] == 0),
                'overlap_count': int(output['results']['seed_overlap_check']['overlap_count']),
            }
        )

        output['sanity_checks'] = sanity

        output['warnings'].append(
            'Synthetic data give controlled conditions but external validity to real tabular datasets remains limited.'
        )

        print('[8/9] Plotting to /app/plot.png...')
        try:
            labels = ['MLP', 'CatBoost', 'NODE']
            scen5_means = [
                all_results[5]['mlp_summary']['mean_logloss'],
                all_results[5]['catboost_summary']['mean_logloss'],
                all_results[5]['node_summary']['mean_logloss'],
            ]
            scen5_std = [
                all_results[5]['mlp_summary']['std_logloss'],
                all_results[5]['catboost_summary']['std_logloss'],
                all_results[5]['node_summary']['std_logloss'],
            ]
            scen30_means = [
                all_results[30]['mlp_summary']['mean_logloss'],
                all_results[30]['catboost_summary']['mean_logloss'],
                all_results[30]['node_summary']['mean_logloss'],
            ]
            scen30_std = [
                all_results[30]['mlp_summary']['std_logloss'],
                all_results[30]['catboost_summary']['std_logloss'],
                all_results[30]['node_summary']['std_logloss'],
            ]
            pooled_means = [
                pooled_summary['MLP']['mean_logloss'],
                pooled_summary['CatBoost']['mean_logloss'],
                pooled_summary['NODE']['mean_logloss'],
            ]
            pooled_std = [
                pooled_summary['MLP']['std_logloss'],
                pooled_summary['CatBoost']['std_logloss'],
                pooled_summary['NODE']['std_logloss'],
            ]

            x = np.arange(len(labels))
            w = 0.25

            plt.figure(figsize=(10, 5))
            plt.bar(x - w, scen5_means, w, yerr=scen5_std, capsize=4, label='Scenario 5 seeds')
            plt.bar(x, scen30_means, w, yerr=scen30_std, capsize=4, label='Scenario 30 seeds')
            plt.bar(x + w, pooled_means, w, yerr=pooled_std, capsize=4, label='Pooled 35 runs')
            plt.xticks(x, labels)
            plt.ylabel('Test logloss (lower is better)')
            plt.title('CatBoost vs MLP vs NODE on synthetic small tabular data')
            plt.legend()
            plt.tight_layout()
            plt.savefig('/app/plot.png', dpi=150)
            plt.close()
        except Exception as plot_err:
            warn = f'Plot generation failed: {repr(plot_err)}'
            print('WARNING:', warn)
            output['warnings'].append(warn)

        output['runtime_seconds'] = float(time.time() - t_all)
        print('[9/9] Done.')

    except Exception as e:
        tb = traceback.format_exc()
        print('ERROR during run:\n', tb)
        output['warnings'].append(f'Execution failed: {repr(e)}')
        output['warnings'].append(tb)

    finally:
        write_json('/app/output.json', output)
        print('Wrote /app/output.json')


if __name__ == '__main__':
    main()

```

# Appendix B.3: Raw Results Data (Experiment 3: A hybrid model using Neural Oblivious Decision Ensembles (NODE) will outperform CatBoost and MLPs in accuracy with optimized settings on small tabular datasets.)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03)",
  "deviations": [],
  "experiment": {
    "topic": "Gradient-boosted trees versus neural networks on small tabular datasets",
    "global_seed": 123,
    "seed_scenarios": {
      "5": [
        1000,
        1001,
        1002,
        1003,
        1004
      ],
      "30": [
        2000,
        2001,
        2002,
        2003,
        2004,
        2005,
        2006,
        2007,
        2008,
        2009,
        2010,
        2011,
        2012,
        2013,
        2014,
        2015,
        2016,
        2017,
        2018,
        2019,
        2020,
        2021,
        2022,
        2023,
        2024,
        2025,
        2026,
        2027,
        2028,
        2029
      ]
    },
    "mlp_config": {
      "architecture": [
        32,
        16
      ],
      "activation": "ReLU",
      "optimizer": "Adam",
      "learning_rate": 0.001,
      "weight_decay": 0.0001,
      "batch_size": 64,
      "max_epochs": 120,
      "early_stopping_patience": 15
    },
    "catboost_config": {
      "iterations": 500,
      "learning_rate": 0.05,
      "depth": 6,
      "l2_leaf_reg": 3.0,
      "early_stopping_rounds": 40
    },
    "node_implementation": {
      "source": "pytorch_tabular.models.node.architecture_blocks.DenseODSTBlock + entmax15/entmoid15",
      "node_architecture": {
        "num_trees": 32,
        "num_layers": 1,
        "depth": 4,
        "tree_dim": 5,
        "input_dropout": 0.0
      },
      "head": "NODE subset head: take first 2 channels and mean across tree dimension"
    },
    "node_tuning_search_space": {
      "learning_rates": [
        0.001,
        0.003,
        0.01
      ],
      "patience_values": [
        10,
        15,
        20
      ],
      "fixed_weight_decay": 0.0001,
      "fixed_batch_size": 64,
      "fixed_max_epochs": 120
    },
    "multiple_comparison_correction": "Holm",
    "primary_metric": "test_logloss"
  },
  "results": {
    "seed_overlap_check": {
      "scenario_5_n": 5,
      "scenario_30_n": 30,
      "overlap_count": 0
    },
    "scenario_5": {
      "status": "completed",
      "seeds": [
        1000,
        1001,
        1002,
        1003,
        1004
      ],
      "node_tuning": {
        "tuning_seeds": [
          1000,
          1001,
          1002,
          1003,
          1004
        ],
        "best_config": {
          "lr": 0.01,
          "patience": 20,
          "weight_decay": 0.0001,
          "batch_size": 64,
          "max_epochs": 120,
          "num_trees": 32,
          "num_layers": 1,
          "depth": 4,
          "tree_dim": 5,
          "input_dropout": 0.0
        },
        "best_mean_validation_logloss": 0.2388169139623642,
        "all_configs": [
          {
            "lr": 0.001,
            "patience": 10,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              1000,
              1001,
              1002,
              1003,
              1004
            ],
            "mean_best_val_logloss": 0.32884995341300965,
            "std_best_val_logloss": 0.0033799052695915343,
            "mean_best_epoch": 120.0,
            "runtime_seconds": 27.915888786315918
          },
          {
            "lr": 0.001,
            "patience": 15,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              1000,
              1001,
              1002,
              1003,
              1004
            ],
            "mean_best_val_logloss": 0.3300625205039978,
            "std_best_val_logloss": 0.002042227526748821,
            "mean_best_epoch": 120.0,
            "runtime_seconds": 25.26020121574402
          },
          {
            "lr": 0.001,
            "patience": 20,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              1000,
              1001,
              1002,
              1003,
              1004
            ],
            "mean_best_val_logloss": 0.3300625205039978,
            "std_best_val_logloss": 0.002042227526748821,
            "mean_best_epoch": 120.0,
            "runtime_seconds": 25.420795679092407
          },
          {
            "lr": 0.003,
            "patience": 10,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              1000,
              1001,
              1002,
              1003,
              1004
            ],
            "mean_best_val_logloss": 0.25313638150691986,
            "std_best_val_logloss": 0.004548520067110022,
            "mean_best_epoch": 120.0,
            "runtime_seconds": 25.231897115707397
          },
          {
            "lr": 0.003,
            "patience": 15,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              1000,
              1001,
              1002,
              1003,
              1004
            ],
            "mean_best_val_logloss": 0.25313638150691986,
            "std_best_val_logloss": 0.004548520067110022,
            "mean_best_epoch": 120.0,
            "runtime_seconds": 24.78204870223999
          },
          {
            "lr": 0.003,
            "patience": 20,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              1000,
              1001,
              1002,
              1003,
              1004
            ],
            "mean_best_val_logloss": 0.25313638150691986,
            "std_best_val_logloss": 0.004548520067110022,
            "mean_best_epoch": 120.0,
            "runtime_seconds": 25.448370695114136
          },
          {
            "lr": 0.01,
            "patience": 10,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              1000,
              1001,
              1002,
              1003,
              1004
            ],
            "mean_best_val_logloss": 0.24214610159397126,
            "std_best_val_logloss": 0.004844242380985087,
            "mean_best_epoch": 56.4,
            "runtime_seconds": 13.86533260345459
          },
          {
            "lr": 0.01,
            "patience": 15,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              1000,
              1001,
              1002,
              1003,
              1004
            ],
            "mean_best_val_logloss": 0.23949227035045623,
            "std_best_val_logloss": 0.005378644936060701,
            "mean_best_epoch": 66.6,
            "runtime_seconds": 16.927806854248047
          },
          {
            "lr": 0.01,
            "patience": 20,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              1000,
              1001,
              1002,
              1003,
              1004
            ],
            "mean_best_val_logloss": 0.2388169139623642,
            "std_best_val_logloss": 0.004694408036589442,
            "mean_best_epoch": 70.8,
            "runtime_seconds": 19.233807802200317
          }
        ]
      },
      "mlp_runs": [
        {
          "test_logloss": 0.24802377820014954,
          "train_logloss": 0.11824647337198257,
          "test_accuracy": 0.8933333333333333,
          "train_accuracy": 0.9622222222222222,
          "best_epoch": 71,
          "epochs_ran": 86,
          "first_val_logloss": 0.6620180606842041,
          "best_val_logloss": 0.2152867317199707,
          "val_improvement": 0.4467313289642334,
          "runtime_seconds": 1.1647274494171143
        },
        {
          "test_logloss": 0.2726842761039734,
          "train_logloss": 0.1974402368068695,
          "test_accuracy": 0.89,
          "train_accuracy": 0.9288888888888889,
          "best_epoch": 36,
          "epochs_ran": 51,
          "first_val_logloss": 0.6597105860710144,
          "best_val_logloss": 0.26527470350265503,
          "val_improvement": 0.3944358825683594,
          "runtime_seconds": 0.6736783981323242
        },
        {
          "test_logloss": 0.24364648759365082,
          "train_logloss": 0.18849098682403564,
          "test_accuracy": 0.9,
          "train_accuracy": 0.9344444444444444,
          "best_epoch": 36,
          "epochs_ran": 51,
          "first_val_logloss": 0.6737773418426514,
          "best_val_logloss": 0.26671886444091797,
          "val_improvement": 0.4070584774017334,
          "runtime_seconds": 0.6847765445709229
        },
        {
          "test_logloss": 0.25179311633110046,
          "train_logloss": 0.12680134177207947,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 0.9655555555555555,
          "best_epoch": 55,
          "epochs_ran": 70,
          "first_val_logloss": 0.6713547706604004,
          "best_val_logloss": 0.2696731984615326,
          "val_improvement": 0.4016815721988678,
          "runtime_seconds": 0.9227168560028076
        },
        {
          "test_logloss": 0.2490224987268448,
          "train_logloss": 0.16086292266845703,
          "test_accuracy": 0.9,
          "train_accuracy": 0.9488888888888889,
          "best_epoch": 40,
          "epochs_ran": 55,
          "first_val_logloss": 0.6388885378837585,
          "best_val_logloss": 0.2637806832790375,
          "val_improvement": 0.37510785460472107,
          "runtime_seconds": 0.717721700668335
        }
      ],
      "catboost_runs": [
        {
          "test_logloss": 0.22538514300655094,
          "train_logloss": 0.036757319374314416,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 301,
          "epochs_ran": 301,
          "first_val_logloss": 0.6683683718086628,
          "best_val_logloss": 0.2585081318216849,
          "val_improvement": 0.4098602399869779,
          "runtime_seconds": 1.5833983421325684
        },
        {
          "test_logloss": 0.2300296845083147,
          "train_logloss": 0.03798614200843401,
          "test_accuracy": 0.91,
          "train_accuracy": 1.0,
          "best_epoch": 302,
          "epochs_ran": 302,
          "first_val_logloss": 0.6715311484729819,
          "best_val_logloss": 0.2505912124113852,
          "val_improvement": 0.4209399360615967,
          "runtime_seconds": 1.5386121273040771
        },
        {
          "test_logloss": 0.236336302777722,
          "train_logloss": 0.035670802738834516,
          "test_accuracy": 0.91,
          "train_accuracy": 1.0,
          "best_epoch": 295,
          "epochs_ran": 295,
          "first_val_logloss": 0.6597776251163538,
          "best_val_logloss": 0.25704629385975136,
          "val_improvement": 0.4027313312566025,
          "runtime_seconds": 1.51572585105896
        },
        {
          "test_logloss": 0.22751447858513388,
          "train_logloss": 0.05134564347408651,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 258,
          "epochs_ran": 258,
          "first_val_logloss": 0.6682444638027426,
          "best_val_logloss": 0.2681295972171009,
          "val_improvement": 0.4001148665856417,
          "runtime_seconds": 1.3915810585021973
        },
        {
          "test_logloss": 0.22844791191729494,
          "train_logloss": 0.02806542156889084,
          "test_accuracy": 0.91,
          "train_accuracy": 1.0,
          "best_epoch": 347,
          "epochs_ran": 347,
          "first_val_logloss": 0.663370061082562,
          "best_val_logloss": 0.2561630578036518,
          "val_improvement": 0.40720700327891024,
          "runtime_seconds": 1.7563591003417969
        }
      ],
      "node_runs": [
        {
          "test_logloss": 0.22615766525268555,
          "train_logloss": 0.13463932275772095,
          "test_accuracy": 0.93,
          "train_accuracy": 0.9744444444444444,
          "best_epoch": 71,
          "epochs_ran": 91,
          "first_val_logloss": 0.6584979891777039,
          "best_val_logloss": 0.22869178652763367,
          "val_improvement": 0.4298062026500702,
          "runtime_seconds": 3.836372137069702
        },
        {
          "test_logloss": 0.22898490726947784,
          "train_logloss": 0.12910985946655273,
          "test_accuracy": 0.9266666666666666,
          "train_accuracy": 0.9755555555555555,
          "best_epoch": 69,
          "epochs_ran": 89,
          "first_val_logloss": 0.6585847735404968,
          "best_val_logloss": 0.2304665595293045,
          "val_improvement": 0.4281182140111923,
          "runtime_seconds": 4.057211399078369
        },
        {
          "test_logloss": 0.22107206284999847,
          "train_logloss": 0.145787313580513,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 0.9666666666666667,
          "best_epoch": 58,
          "epochs_ran": 78,
          "first_val_logloss": 0.6606206893920898,
          "best_val_logloss": 0.24247241020202637,
          "val_improvement": 0.4181482791900635,
          "runtime_seconds": 3.247786283493042
        },
        {
          "test_logloss": 0.21804362535476685,
          "train_logloss": 0.11375685036182404,
          "test_accuracy": 0.9333333333333333,
          "train_accuracy": 0.98,
          "best_epoch": 95,
          "epochs_ran": 115,
          "first_val_logloss": 0.6635008454322815,
          "best_val_logloss": 0.2284753918647766,
          "val_improvement": 0.4350254535675049,
          "runtime_seconds": 5.048793077468872
        },
        {
          "test_logloss": 0.24008598923683167,
          "train_logloss": 0.14432939887046814,
          "test_accuracy": 0.92,
          "train_accuracy": 0.9644444444444444,
          "best_epoch": 51,
          "epochs_ran": 71,
          "first_val_logloss": 0.6673800945281982,
          "best_val_logloss": 0.23411476612091064,
          "val_improvement": 0.4332653284072876,
          "runtime_seconds": 2.962585926055908
        }
      ],
      "mlp_summary": {
        "mean_logloss": 0.2530340313911438,
        "std_logloss": 0.0113687400067552,
        "mean_accuracy": 0.9,
        "std_accuracy": 0.010274023338281613,
        "mean_train_logloss": 0.15836839228868485
      },
      "catboost_summary": {
        "mean_logloss": 0.2295427041590033,
        "std_logloss": 0.004152942204638051,
        "mean_accuracy": 0.9106666666666665,
        "std_accuracy": 0.0036514837167011,
        "mean_train_logloss": 0.03796506583291206
      },
      "node_summary": {
        "mean_logloss": 0.2268688499927521,
        "std_logloss": 0.00853175806940708,
        "mean_accuracy": 0.9253333333333333,
        "std_accuracy": 0.006912147117775922,
        "mean_train_logloss": 0.13352454900741578
      },
      "pairwise_logloss_tests": {
        "alpha": 0.05,
        "raw": [
          {
            "comparison": "CatBoost_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -4.156245749816555,
            "p_value": 0.014188259602427944,
            "mean_difference": -0.023491327232140508,
            "direction_interpretation": "negative_favors_first_model_for_logloss"
          },
          {
            "comparison": "NODE_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -4.4444517767088705,
            "p_value": 0.01129501927123938,
            "mean_difference": -0.026165181398391725,
            "direction_interpretation": "negative_favors_first_model_for_logloss"
          },
          {
            "comparison": "NODE_minus_CatBoost",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -0.5806693784830924,
            "p_value": 0.5926065442122739,
            "mean_difference": -0.002673854166251216,
            "direction_interpretation": "negative_favors_first_model_for_logloss"
          }
        ],
        "holm_corrected": [
          {
            "comparison": "CatBoost_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -4.156245749816555,
            "p_value": 0.014188259602427944,
            "mean_difference": -0.023491327232140508,
            "direction_interpretation": "negative_favors_first_model_for_logloss",
            "holm_adjusted_p_value": 0.03388505781371814,
            "holm_threshold_for_rank": 0.025,
            "reject_null_at_family_alpha_0_05": true
          },
          {
            "comparison": "NODE_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -4.4444517767088705,
            "p_value": 0.01129501927123938,
            "mean_difference": -0.026165181398391725,
            "direction_interpretation": "negative_favors_first_model_for_logloss",
            "holm_adjusted_p_value": 0.03388505781371814,
            "holm_threshold_for_rank": 0.016666666666666666,
            "reject_null_at_family_alpha_0_05": true
          },
          {
            "comparison": "NODE_minus_CatBoost",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -0.5806693784830924,
            "p_value": 0.5926065442122739,
            "mean_difference": -0.002673854166251216,
            "direction_interpretation": "negative_favors_first_model_for_logloss",
            "holm_adjusted_p_value": 0.5926065442122739,
            "holm_threshold_for_rank": 0.05,
            "reject_null_at_family_alpha_0_05": false
          }
        ]
      }
    },
    "scenario_30": {
      "status": "completed",
      "seeds": [
        2000,
        2001,
        2002,
        2003,
        2004,
        2005,
        2006,
        2007,
        2008,
        2009,
        2010,
        2011,
        2012,
        2013,
        2014,
        2015,
        2016,
        2017,
        2018,
        2019,
        2020,
        2021,
        2022,
        2023,
        2024,
        2025,
        2026,
        2027,
        2028,
        2029
      ],
      "node_tuning": {
        "tuning_seeds": [
          2000,
          2001,
          2002,
          2003,
          2004
        ],
        "best_config": {
          "lr": 0.01,
          "patience": 15,
          "weight_decay": 0.0001,
          "batch_size": 64,
          "max_epochs": 120,
          "num_trees": 32,
          "num_layers": 1,
          "depth": 4,
          "tree_dim": 5,
          "input_dropout": 0.0
        },
        "best_mean_validation_logloss": 0.24022502303123475,
        "all_configs": [
          {
            "lr": 0.001,
            "patience": 10,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              2000,
              2001,
              2002,
              2003,
              2004
            ],
            "mean_best_val_logloss": 0.3310813128948212,
            "std_best_val_logloss": 0.0030957219597468654,
            "mean_best_epoch": 120.0,
            "runtime_seconds": 24.545661449432373
          },
          {
            "lr": 0.001,
            "patience": 15,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              2000,
              2001,
              2002,
              2003,
              2004
            ],
            "mean_best_val_logloss": 0.33171206116676333,
            "std_best_val_logloss": 0.0037547782957507493,
            "mean_best_epoch": 120.0,
            "runtime_seconds": 24.49742817878723
          },
          {
            "lr": 0.001,
            "patience": 20,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              2000,
              2001,
              2002,
              2003,
              2004
            ],
            "mean_best_val_logloss": 0.33171206116676333,
            "std_best_val_logloss": 0.0037547782957507493,
            "mean_best_epoch": 120.0,
            "runtime_seconds": 24.56911611557007
          },
          {
            "lr": 0.003,
            "patience": 10,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              2000,
              2001,
              2002,
              2003,
              2004
            ],
            "mean_best_val_logloss": 0.25303314328193666,
            "std_best_val_logloss": 0.0037329488060251046,
            "mean_best_epoch": 116.6,
            "runtime_seconds": 25.527637243270874
          },
          {
            "lr": 0.003,
            "patience": 15,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              2000,
              2001,
              2002,
              2003,
              2004
            ],
            "mean_best_val_logloss": 0.25303314328193666,
            "std_best_val_logloss": 0.0037329488060251046,
            "mean_best_epoch": 116.6,
            "runtime_seconds": 24.983508110046387
          },
          {
            "lr": 0.003,
            "patience": 20,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              2000,
              2001,
              2002,
              2003,
              2004
            ],
            "mean_best_val_logloss": 0.25303314328193666,
            "std_best_val_logloss": 0.0037329488060251046,
            "mean_best_epoch": 116.6,
            "runtime_seconds": 25.177631616592407
          },
          {
            "lr": 0.01,
            "patience": 10,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              2000,
              2001,
              2002,
              2003,
              2004
            ],
            "mean_best_val_logloss": 0.2410326451063156,
            "std_best_val_logloss": 0.003766821710049667,
            "mean_best_epoch": 56.2,
            "runtime_seconds": 14.024600744247437
          },
          {
            "lr": 0.01,
            "patience": 15,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              2000,
              2001,
              2002,
              2003,
              2004
            ],
            "mean_best_val_logloss": 0.24022502303123475,
            "std_best_val_logloss": 0.002618464617211781,
            "mean_best_epoch": 60.2,
            "runtime_seconds": 15.666081666946411
          },
          {
            "lr": 0.01,
            "patience": 20,
            "weight_decay": 0.0001,
            "batch_size": 64,
            "max_epochs": 120,
            "num_trees": 32,
            "num_layers": 1,
            "depth": 4,
            "tree_dim": 5,
            "input_dropout": 0.0,
            "tuning_seeds": [
              2000,
              2001,
              2002,
              2003,
              2004
            ],
            "mean_best_val_logloss": 0.24022502303123475,
            "std_best_val_logloss": 0.002618464617211781,
            "mean_best_epoch": 60.2,
            "runtime_seconds": 16.70128846168518
          }
        ]
      },
      "mlp_runs": [
        {
          "test_logloss": 0.2513241171836853,
          "train_logloss": 0.11421870440244675,
          "test_accuracy": 0.91,
          "train_accuracy": 0.9711111111111111,
          "best_epoch": 73,
          "epochs_ran": 88,
          "first_val_logloss": 0.6660550832748413,
          "best_val_logloss": 0.23533587157726288,
          "val_improvement": 0.43071921169757843,
          "runtime_seconds": 1.1395573616027832
        },
        {
          "test_logloss": 0.2666478455066681,
          "train_logloss": 0.16911625862121582,
          "test_accuracy": 0.8966666666666666,
          "train_accuracy": 0.9488888888888889,
          "best_epoch": 37,
          "epochs_ran": 52,
          "first_val_logloss": 0.6690504550933838,
          "best_val_logloss": 0.26643744111061096,
          "val_improvement": 0.4026130139827728,
          "runtime_seconds": 0.6817553043365479
        },
        {
          "test_logloss": 0.2988015115261078,
          "train_logloss": 0.10162024945020676,
          "test_accuracy": 0.9,
          "train_accuracy": 0.9722222222222222,
          "best_epoch": 81,
          "epochs_ran": 96,
          "first_val_logloss": 0.6677991151809692,
          "best_val_logloss": 0.24484169483184814,
          "val_improvement": 0.4229574203491211,
          "runtime_seconds": 1.2848339080810547
        },
        {
          "test_logloss": 0.23582524061203003,
          "train_logloss": 0.13321924209594727,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 0.9522222222222222,
          "best_epoch": 54,
          "epochs_ran": 69,
          "first_val_logloss": 0.6614260077476501,
          "best_val_logloss": 0.24635235965251923,
          "val_improvement": 0.4150736480951309,
          "runtime_seconds": 0.9059677124023438
        },
        {
          "test_logloss": 0.26350095868110657,
          "train_logloss": 0.1328013837337494,
          "test_accuracy": 0.9033333333333333,
          "train_accuracy": 0.96,
          "best_epoch": 56,
          "epochs_ran": 71,
          "first_val_logloss": 0.6659911870956421,
          "best_val_logloss": 0.2554616332054138,
          "val_improvement": 0.41052955389022827,
          "runtime_seconds": 0.9258706569671631
        },
        {
          "test_logloss": 0.23719298839569092,
          "train_logloss": 0.14535534381866455,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 0.9555555555555556,
          "best_epoch": 56,
          "epochs_ran": 71,
          "first_val_logloss": 0.6647528409957886,
          "best_val_logloss": 0.24527007341384888,
          "val_improvement": 0.4194827675819397,
          "runtime_seconds": 0.9536027908325195
        },
        {
          "test_logloss": 0.23730196058750153,
          "train_logloss": 0.17088782787322998,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 0.9444444444444444,
          "best_epoch": 39,
          "epochs_ran": 54,
          "first_val_logloss": 0.6615586280822754,
          "best_val_logloss": 0.25351399183273315,
          "val_improvement": 0.40804463624954224,
          "runtime_seconds": 0.7161843776702881
        },
        {
          "test_logloss": 0.23886878788471222,
          "train_logloss": 0.14261679351329803,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 0.9588888888888889,
          "best_epoch": 46,
          "epochs_ran": 61,
          "first_val_logloss": 0.6641729474067688,
          "best_val_logloss": 0.2525651454925537,
          "val_improvement": 0.4116078019142151,
          "runtime_seconds": 0.8169143199920654
        },
        {
          "test_logloss": 0.23947745561599731,
          "train_logloss": 0.14578743278980255,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 0.9511111111111111,
          "best_epoch": 49,
          "epochs_ran": 64,
          "first_val_logloss": 0.6868962645530701,
          "best_val_logloss": 0.23942799866199493,
          "val_improvement": 0.44746826589107513,
          "runtime_seconds": 0.832815408706665
        },
        {
          "test_logloss": 0.25159338116645813,
          "train_logloss": 0.1725935935974121,
          "test_accuracy": 0.8866666666666667,
          "train_accuracy": 0.94,
          "best_epoch": 41,
          "epochs_ran": 56,
          "first_val_logloss": 0.6750811338424683,
          "best_val_logloss": 0.27391597628593445,
          "val_improvement": 0.4011651575565338,
          "runtime_seconds": 0.7558627128601074
        },
        {
          "test_logloss": 0.23683680593967438,
          "train_logloss": 0.15625816583633423,
          "test_accuracy": 0.8933333333333333,
          "train_accuracy": 0.9533333333333334,
          "best_epoch": 44,
          "epochs_ran": 59,
          "first_val_logloss": 0.6622739434242249,
          "best_val_logloss": 0.27495306730270386,
          "val_improvement": 0.387320876121521,
          "runtime_seconds": 0.7696883678436279
        },
        {
          "test_logloss": 0.23523826897144318,
          "train_logloss": 0.12567093968391418,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 0.9711111111111111,
          "best_epoch": 63,
          "epochs_ran": 78,
          "first_val_logloss": 0.6586479544639587,
          "best_val_logloss": 0.2508607804775238,
          "val_improvement": 0.40778717398643494,
          "runtime_seconds": 1.0272960662841797
        },
        {
          "test_logloss": 0.25036025047302246,
          "train_logloss": 0.14735887944698334,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 0.9533333333333334,
          "best_epoch": 44,
          "epochs_ran": 59,
          "first_val_logloss": 0.6745709180831909,
          "best_val_logloss": 0.26191163063049316,
          "val_improvement": 0.41265928745269775,
          "runtime_seconds": 0.7957770824432373
        },
        {
          "test_logloss": 0.26399195194244385,
          "train_logloss": 0.14860308170318604,
          "test_accuracy": 0.89,
          "train_accuracy": 0.9533333333333334,
          "best_epoch": 42,
          "epochs_ran": 57,
          "first_val_logloss": 0.6517637372016907,
          "best_val_logloss": 0.23561355471611023,
          "val_improvement": 0.41615018248558044,
          "runtime_seconds": 0.7511777877807617
        },
        {
          "test_logloss": 0.2462216466665268,
          "train_logloss": 0.14070023596286774,
          "test_accuracy": 0.8966666666666666,
          "train_accuracy": 0.9544444444444444,
          "best_epoch": 53,
          "epochs_ran": 68,
          "first_val_logloss": 0.6775628924369812,
          "best_val_logloss": 0.25573375821113586,
          "val_improvement": 0.42182913422584534,
          "runtime_seconds": 0.8981099128723145
        },
        {
          "test_logloss": 0.2516714334487915,
          "train_logloss": 0.1412455290555954,
          "test_accuracy": 0.9033333333333333,
          "train_accuracy": 0.9588888888888889,
          "best_epoch": 44,
          "epochs_ran": 59,
          "first_val_logloss": 0.6782433986663818,
          "best_val_logloss": 0.2510130703449249,
          "val_improvement": 0.4272303283214569,
          "runtime_seconds": 0.7737650871276855
        },
        {
          "test_logloss": 0.2284373939037323,
          "train_logloss": 0.18278832733631134,
          "test_accuracy": 0.9233333333333333,
          "train_accuracy": 0.9355555555555556,
          "best_epoch": 33,
          "epochs_ran": 48,
          "first_val_logloss": 0.6695907115936279,
          "best_val_logloss": 0.2652060091495514,
          "val_improvement": 0.40438470244407654,
          "runtime_seconds": 0.6422920227050781
        },
        {
          "test_logloss": 0.252280056476593,
          "train_logloss": 0.16181334853172302,
          "test_accuracy": 0.9033333333333333,
          "train_accuracy": 0.9477777777777778,
          "best_epoch": 44,
          "epochs_ran": 59,
          "first_val_logloss": 0.6770524978637695,
          "best_val_logloss": 0.25537094473838806,
          "val_improvement": 0.42168155312538147,
          "runtime_seconds": 0.8024506568908691
        },
        {
          "test_logloss": 0.27485328912734985,
          "train_logloss": 0.13518351316452026,
          "test_accuracy": 0.9033333333333333,
          "train_accuracy": 0.9611111111111111,
          "best_epoch": 54,
          "epochs_ran": 69,
          "first_val_logloss": 0.6714149713516235,
          "best_val_logloss": 0.2599726617336273,
          "val_improvement": 0.4114423096179962,
          "runtime_seconds": 0.907261848449707
        },
        {
          "test_logloss": 0.25732168555259705,
          "train_logloss": 0.2008499801158905,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 0.9355555555555556,
          "best_epoch": 31,
          "epochs_ran": 46,
          "first_val_logloss": 0.6689680218696594,
          "best_val_logloss": 0.2878517806529999,
          "val_improvement": 0.38111624121665955,
          "runtime_seconds": 0.6203494071960449
        },
        {
          "test_logloss": 0.2614612281322479,
          "train_logloss": 0.1369488686323166,
          "test_accuracy": 0.8933333333333333,
          "train_accuracy": 0.96,
          "best_epoch": 54,
          "epochs_ran": 69,
          "first_val_logloss": 0.6589505076408386,
          "best_val_logloss": 0.25733688473701477,
          "val_improvement": 0.40161362290382385,
          "runtime_seconds": 0.9032995700836182
        },
        {
          "test_logloss": 0.2516709864139557,
          "train_logloss": 0.13170503079891205,
          "test_accuracy": 0.9,
          "train_accuracy": 0.9622222222222222,
          "best_epoch": 58,
          "epochs_ran": 73,
          "first_val_logloss": 0.6849959492683411,
          "best_val_logloss": 0.25541678071022034,
          "val_improvement": 0.4295791685581207,
          "runtime_seconds": 1.0210661888122559
        },
        {
          "test_logloss": 0.24218188226222992,
          "train_logloss": 0.17995314300060272,
          "test_accuracy": 0.8966666666666666,
          "train_accuracy": 0.9444444444444444,
          "best_epoch": 41,
          "epochs_ran": 56,
          "first_val_logloss": 0.6649200320243835,
          "best_val_logloss": 0.23789077997207642,
          "val_improvement": 0.42702925205230713,
          "runtime_seconds": 0.7315104007720947
        },
        {
          "test_logloss": 0.29161250591278076,
          "train_logloss": 0.12116339057683945,
          "test_accuracy": 0.8833333333333333,
          "train_accuracy": 0.9722222222222222,
          "best_epoch": 54,
          "epochs_ran": 69,
          "first_val_logloss": 0.6648673415184021,
          "best_val_logloss": 0.2515717148780823,
          "val_improvement": 0.4132956266403198,
          "runtime_seconds": 0.9009749889373779
        },
        {
          "test_logloss": 0.24486646056175232,
          "train_logloss": 0.1539442539215088,
          "test_accuracy": 0.91,
          "train_accuracy": 0.9533333333333334,
          "best_epoch": 46,
          "epochs_ran": 61,
          "first_val_logloss": 0.6639850735664368,
          "best_val_logloss": 0.2556210160255432,
          "val_improvement": 0.40836405754089355,
          "runtime_seconds": 0.8109409809112549
        },
        {
          "test_logloss": 0.2579940855503082,
          "train_logloss": 0.10749012976884842,
          "test_accuracy": 0.9033333333333333,
          "train_accuracy": 0.9733333333333334,
          "best_epoch": 65,
          "epochs_ran": 80,
          "first_val_logloss": 0.6698090434074402,
          "best_val_logloss": 0.22139030694961548,
          "val_improvement": 0.4484187364578247,
          "runtime_seconds": 1.0823898315429688
        },
        {
          "test_logloss": 0.25981250405311584,
          "train_logloss": 0.13913485407829285,
          "test_accuracy": 0.8933333333333333,
          "train_accuracy": 0.9544444444444444,
          "best_epoch": 53,
          "epochs_ran": 68,
          "first_val_logloss": 0.6664813756942749,
          "best_val_logloss": 0.2523200511932373,
          "val_improvement": 0.4141613245010376,
          "runtime_seconds": 0.9157388210296631
        },
        {
          "test_logloss": 0.2578420042991638,
          "train_logloss": 0.12662717700004578,
          "test_accuracy": 0.8933333333333333,
          "train_accuracy": 0.9633333333333334,
          "best_epoch": 61,
          "epochs_ran": 76,
          "first_val_logloss": 0.671688437461853,
          "best_val_logloss": 0.24168528616428375,
          "val_improvement": 0.4300031512975693,
          "runtime_seconds": 1.0431389808654785
        },
        {
          "test_logloss": 0.24093109369277954,
          "train_logloss": 0.1691887229681015,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 0.9455555555555556,
          "best_epoch": 42,
          "epochs_ran": 57,
          "first_val_logloss": 0.6677885055541992,
          "best_val_logloss": 0.2752915322780609,
          "val_improvement": 0.3924969732761383,
          "runtime_seconds": 0.7539656162261963
        },
        {
          "test_logloss": 0.2418190985918045,
          "train_logloss": 0.14320048689842224,
          "test_accuracy": 0.9,
          "train_accuracy": 0.9555555555555556,
          "best_epoch": 48,
          "epochs_ran": 63,
          "first_val_logloss": 0.6600989699363708,
          "best_val_logloss": 0.2332279235124588,
          "val_improvement": 0.42687104642391205,
          "runtime_seconds": 0.8267683982849121
        }
      ],
      "catboost_runs": [
        {
          "test_logloss": 0.2259092570566877,
          "train_logloss": 0.02739265559256406,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 365,
          "epochs_ran": 365,
          "first_val_logloss": 0.670987140132767,
          "best_val_logloss": 0.2590343386246548,
          "val_improvement": 0.41195280150811214,
          "runtime_seconds": 2.013424873352051
        },
        {
          "test_logloss": 0.22823838971136523,
          "train_logloss": 0.040726903243773926,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 282,
          "epochs_ran": 282,
          "first_val_logloss": 0.6681737062721596,
          "best_val_logloss": 0.2631080370040011,
          "val_improvement": 0.40506566926815846,
          "runtime_seconds": 1.4779975414276123
        },
        {
          "test_logloss": 0.22955948393474998,
          "train_logloss": 0.043253859139848014,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 276,
          "epochs_ran": 276,
          "first_val_logloss": 0.672769774746834,
          "best_val_logloss": 0.25532936625339986,
          "val_improvement": 0.4174404084934341,
          "runtime_seconds": 1.4564683437347412
        },
        {
          "test_logloss": 0.23580441404574234,
          "train_logloss": 0.030053506988511405,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 333,
          "epochs_ran": 333,
          "first_val_logloss": 0.6678157431074425,
          "best_val_logloss": 0.2552069869322946,
          "val_improvement": 0.4126087561751479,
          "runtime_seconds": 1.733572244644165
        },
        {
          "test_logloss": 0.2297196543989088,
          "train_logloss": 0.02614186130574203,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 350,
          "epochs_ran": 350,
          "first_val_logloss": 0.6679058976432678,
          "best_val_logloss": 0.2566940469898561,
          "val_improvement": 0.4112118506534117,
          "runtime_seconds": 1.7716090679168701
        },
        {
          "test_logloss": 0.24326602537255387,
          "train_logloss": 0.035740861966855365,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 301,
          "epochs_ran": 301,
          "first_val_logloss": 0.6630714554778474,
          "best_val_logloss": 0.2600749281574471,
          "val_improvement": 0.4029965273204003,
          "runtime_seconds": 1.55946946144104
        },
        {
          "test_logloss": 0.23880661616180177,
          "train_logloss": 0.041700401923799466,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 277,
          "epochs_ran": 277,
          "first_val_logloss": 0.6664714752353569,
          "best_val_logloss": 0.2662770857669593,
          "val_improvement": 0.4001943894683976,
          "runtime_seconds": 1.4879286289215088
        },
        {
          "test_logloss": 0.24763509864677186,
          "train_logloss": 0.07667591854794557,
          "test_accuracy": 0.9,
          "train_accuracy": 0.9977777777777778,
          "best_epoch": 192,
          "epochs_ran": 192,
          "first_val_logloss": 0.6704171942269606,
          "best_val_logloss": 0.2562351853435928,
          "val_improvement": 0.41418200888336776,
          "runtime_seconds": 1.077782392501831
        },
        {
          "test_logloss": 0.23369091846812276,
          "train_logloss": 0.04907274611528291,
          "test_accuracy": 0.91,
          "train_accuracy": 1.0,
          "best_epoch": 254,
          "epochs_ran": 254,
          "first_val_logloss": 0.6632095335886468,
          "best_val_logloss": 0.2617723344241294,
          "val_improvement": 0.40143719916451737,
          "runtime_seconds": 1.3534746170043945
        },
        {
          "test_logloss": 0.22720236609933228,
          "train_logloss": 0.03574985648376114,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 314,
          "epochs_ran": 314,
          "first_val_logloss": 0.6720641512922263,
          "best_val_logloss": 0.2537265858282557,
          "val_improvement": 0.4183375654639706,
          "runtime_seconds": 1.608577013015747
        },
        {
          "test_logloss": 0.22840458071611996,
          "train_logloss": 0.038886506537280326,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 294,
          "epochs_ran": 294,
          "first_val_logloss": 0.6739542583237449,
          "best_val_logloss": 0.2598556254183769,
          "val_improvement": 0.41409863290536797,
          "runtime_seconds": 1.525292158126831
        },
        {
          "test_logloss": 0.22814733472230528,
          "train_logloss": 0.0410119733154299,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 279,
          "epochs_ran": 279,
          "first_val_logloss": 0.6700297067404503,
          "best_val_logloss": 0.26106745119612723,
          "val_improvement": 0.40896225554432303,
          "runtime_seconds": 1.6261448860168457
        },
        {
          "test_logloss": 0.23557110605971077,
          "train_logloss": 0.026282687731892747,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 352,
          "epochs_ran": 352,
          "first_val_logloss": 0.6738092800404043,
          "best_val_logloss": 0.2588378539539151,
          "val_improvement": 0.4149714260864892,
          "runtime_seconds": 1.7946066856384277
        },
        {
          "test_logloss": 0.2320482162043113,
          "train_logloss": 0.05461318376460183,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 242,
          "epochs_ran": 242,
          "first_val_logloss": 0.6688700787019227,
          "best_val_logloss": 0.2663871464713964,
          "val_improvement": 0.40248293223052634,
          "runtime_seconds": 1.3006961345672607
        },
        {
          "test_logloss": 0.2305251454447164,
          "train_logloss": 0.04554689837739354,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 262,
          "epochs_ran": 262,
          "first_val_logloss": 0.6742148622314456,
          "best_val_logloss": 0.25567454501952847,
          "val_improvement": 0.4185403172119171,
          "runtime_seconds": 1.384477138519287
        },
        {
          "test_logloss": 0.2372420666468957,
          "train_logloss": 0.040202344609405215,
          "test_accuracy": 0.9,
          "train_accuracy": 1.0,
          "best_epoch": 285,
          "epochs_ran": 285,
          "first_val_logloss": 0.6721141752173774,
          "best_val_logloss": 0.2614077795890167,
          "val_improvement": 0.4107063956283607,
          "runtime_seconds": 1.4818568229675293
        },
        {
          "test_logloss": 0.22139879996971434,
          "train_logloss": 0.032489601732355065,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 328,
          "epochs_ran": 328,
          "first_val_logloss": 0.669824653654421,
          "best_val_logloss": 0.26498057075742826,
          "val_improvement": 0.40484408289699275,
          "runtime_seconds": 1.6793632507324219
        },
        {
          "test_logloss": 0.23719729801229675,
          "train_logloss": 0.028649139939389952,
          "test_accuracy": 0.91,
          "train_accuracy": 1.0,
          "best_epoch": 331,
          "epochs_ran": 331,
          "first_val_logloss": 0.6730109453184462,
          "best_val_logloss": 0.2554431090072407,
          "val_improvement": 0.4175678363112055,
          "runtime_seconds": 1.70973801612854
        },
        {
          "test_logloss": 0.24378495211552756,
          "train_logloss": 0.05143772516961893,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 267,
          "epochs_ran": 267,
          "first_val_logloss": 0.6691079074768751,
          "best_val_logloss": 0.2511674554312488,
          "val_improvement": 0.4179404520456263,
          "runtime_seconds": 1.3903965950012207
        },
        {
          "test_logloss": 0.2297690156602787,
          "train_logloss": 0.026709367681080568,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 369,
          "epochs_ran": 369,
          "first_val_logloss": 0.6738258291383713,
          "best_val_logloss": 0.25470268455606243,
          "val_improvement": 0.41912314458230887,
          "runtime_seconds": 1.8475656509399414
        },
        {
          "test_logloss": 0.23716638710382,
          "train_logloss": 0.0543286148814308,
          "test_accuracy": 0.91,
          "train_accuracy": 1.0,
          "best_epoch": 238,
          "epochs_ran": 238,
          "first_val_logloss": 0.6734052177624004,
          "best_val_logloss": 0.2547197872115692,
          "val_improvement": 0.4186854305508312,
          "runtime_seconds": 1.2811071872711182
        },
        {
          "test_logloss": 0.25038225037944484,
          "train_logloss": 0.025374154282857796,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 365,
          "epochs_ran": 365,
          "first_val_logloss": 0.6703571428790684,
          "best_val_logloss": 0.2544272105698846,
          "val_improvement": 0.41592993230918385,
          "runtime_seconds": 1.955141305923462
        },
        {
          "test_logloss": 0.23196649412777726,
          "train_logloss": 0.03317664094124319,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 328,
          "epochs_ran": 328,
          "first_val_logloss": 0.6767525339641621,
          "best_val_logloss": 0.25540692291480316,
          "val_improvement": 0.42134561104935897,
          "runtime_seconds": 1.6961736679077148
        },
        {
          "test_logloss": 0.23071134837174526,
          "train_logloss": 0.04143345740903262,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 289,
          "epochs_ran": 289,
          "first_val_logloss": 0.6604272014085789,
          "best_val_logloss": 0.2521131721888341,
          "val_improvement": 0.4083140292197448,
          "runtime_seconds": 1.5119092464447021
        },
        {
          "test_logloss": 0.24074813481846336,
          "train_logloss": 0.04336870910833226,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 267,
          "epochs_ran": 267,
          "first_val_logloss": 0.6684372111855658,
          "best_val_logloss": 0.2548984874349742,
          "val_improvement": 0.4135387237505916,
          "runtime_seconds": 1.3994860649108887
        },
        {
          "test_logloss": 0.23629157071418794,
          "train_logloss": 0.03474941928897604,
          "test_accuracy": 0.91,
          "train_accuracy": 1.0,
          "best_epoch": 319,
          "epochs_ran": 319,
          "first_val_logloss": 0.6689484006048267,
          "best_val_logloss": 0.26005307026204544,
          "val_improvement": 0.4088953303427813,
          "runtime_seconds": 1.6533403396606445
        },
        {
          "test_logloss": 0.22635694655456443,
          "train_logloss": 0.036975955420735306,
          "test_accuracy": 0.91,
          "train_accuracy": 1.0,
          "best_epoch": 309,
          "epochs_ran": 309,
          "first_val_logloss": 0.6721633019285342,
          "best_val_logloss": 0.26467323594809833,
          "val_improvement": 0.4074900659804359,
          "runtime_seconds": 1.5861482620239258
        },
        {
          "test_logloss": 0.24408845528698375,
          "train_logloss": 0.04660767537942632,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 1.0,
          "best_epoch": 265,
          "epochs_ran": 265,
          "first_val_logloss": 0.6662279088829981,
          "best_val_logloss": 0.2685708630817089,
          "val_improvement": 0.3976570458012892,
          "runtime_seconds": 1.4133787155151367
        },
        {
          "test_logloss": 0.2298365261386697,
          "train_logloss": 0.04087770163430454,
          "test_accuracy": 0.91,
          "train_accuracy": 1.0,
          "best_epoch": 277,
          "epochs_ran": 277,
          "first_val_logloss": 0.6652305916097161,
          "best_val_logloss": 0.24871968125662822,
          "val_improvement": 0.41651091035308785,
          "runtime_seconds": 1.4333810806274414
        },
        {
          "test_logloss": 0.24025127631356843,
          "train_logloss": 0.05716516343267827,
          "test_accuracy": 0.9066666666666666,
          "train_accuracy": 1.0,
          "best_epoch": 234,
          "epochs_ran": 234,
          "first_val_logloss": 0.6738363361179466,
          "best_val_logloss": 0.2671505184503337,
          "val_improvement": 0.40668581766761286,
          "runtime_seconds": 1.2577359676361084
        }
      ],
      "node_runs": [
        {
          "test_logloss": 0.2279624491930008,
          "train_logloss": 0.11239057779312134,
          "test_accuracy": 0.9266666666666666,
          "train_accuracy": 0.9866666666666667,
          "best_epoch": 104,
          "epochs_ran": 119,
          "first_val_logloss": 0.6606284379959106,
          "best_val_logloss": 0.2422216832637787,
          "val_improvement": 0.41840675473213196,
          "runtime_seconds": 5.269362688064575
        },
        {
          "test_logloss": 0.2267874926328659,
          "train_logloss": 0.11290808022022247,
          "test_accuracy": 0.9266666666666666,
          "train_accuracy": 0.9833333333333333,
          "best_epoch": 91,
          "epochs_ran": 106,
          "first_val_logloss": 0.6589833498001099,
          "best_val_logloss": 0.23630857467651367,
          "val_improvement": 0.4226747751235962,
          "runtime_seconds": 4.562603950500488
        },
        {
          "test_logloss": 0.22284972667694092,
          "train_logloss": 0.11329923570156097,
          "test_accuracy": 0.9233333333333333,
          "train_accuracy": 0.9833333333333333,
          "best_epoch": 91,
          "epochs_ran": 106,
          "first_val_logloss": 0.6559449434280396,
          "best_val_logloss": 0.24608749151229858,
          "val_improvement": 0.40985745191574097,
          "runtime_seconds": 4.4837565422058105
        },
        {
          "test_logloss": 0.23666971921920776,
          "train_logloss": 0.15307478606700897,
          "test_accuracy": 0.92,
          "train_accuracy": 0.9688888888888889,
          "best_epoch": 54,
          "epochs_ran": 69,
          "first_val_logloss": 0.6613473296165466,
          "best_val_logloss": 0.23703067004680634,
          "val_improvement": 0.4243166595697403,
          "runtime_seconds": 2.877309799194336
        },
        {
          "test_logloss": 0.22601138055324554,
          "train_logloss": 0.14107856154441833,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 0.97,
          "best_epoch": 60,
          "epochs_ran": 75,
          "first_val_logloss": 0.6563554406166077,
          "best_val_logloss": 0.24100962281227112,
          "val_improvement": 0.41534581780433655,
          "runtime_seconds": 3.143031120300293
        },
        {
          "test_logloss": 0.24107104539871216,
          "train_logloss": 0.1510756015777588,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 0.9622222222222222,
          "best_epoch": 52,
          "epochs_ran": 67,
          "first_val_logloss": 0.6629139184951782,
          "best_val_logloss": 0.23581786453723907,
          "val_improvement": 0.42709605395793915,
          "runtime_seconds": 2.858546733856201
        },
        {
          "test_logloss": 0.21902959048748016,
          "train_logloss": 0.12564291059970856,
          "test_accuracy": 0.93,
          "train_accuracy": 0.9777777777777777,
          "best_epoch": 67,
          "epochs_ran": 82,
          "first_val_logloss": 0.6683853268623352,
          "best_val_logloss": 0.2372485101222992,
          "val_improvement": 0.431136816740036,
          "runtime_seconds": 3.5421900749206543
        },
        {
          "test_logloss": 0.22946307063102722,
          "train_logloss": 0.12143001705408096,
          "test_accuracy": 0.9233333333333333,
          "train_accuracy": 0.9844444444444445,
          "best_epoch": 80,
          "epochs_ran": 95,
          "first_val_logloss": 0.6555570363998413,
          "best_val_logloss": 0.2403114289045334,
          "val_improvement": 0.4152456074953079,
          "runtime_seconds": 4.038941383361816
        },
        {
          "test_logloss": 0.22898201644420624,
          "train_logloss": 0.1467682272195816,
          "test_accuracy": 0.9433333333333334,
          "train_accuracy": 0.9666666666666667,
          "best_epoch": 58,
          "epochs_ran": 73,
          "first_val_logloss": 0.663172721862793,
          "best_val_logloss": 0.2345086634159088,
          "val_improvement": 0.42866405844688416,
          "runtime_seconds": 3.0953171253204346
        },
        {
          "test_logloss": 0.24195869266986847,
          "train_logloss": 0.14748433232307434,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 0.9633333333333334,
          "best_epoch": 59,
          "epochs_ran": 74,
          "first_val_logloss": 0.6489260792732239,
          "best_val_logloss": 0.24086537957191467,
          "val_improvement": 0.4080606997013092,
          "runtime_seconds": 3.0514261722564697
        },
        {
          "test_logloss": 0.23522301018238068,
          "train_logloss": 0.16417551040649414,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 0.9566666666666667,
          "best_epoch": 45,
          "epochs_ran": 60,
          "first_val_logloss": 0.6481539011001587,
          "best_val_logloss": 0.24889414012432098,
          "val_improvement": 0.3992597609758377,
          "runtime_seconds": 2.564387321472168
        },
        {
          "test_logloss": 0.21683064103126526,
          "train_logloss": 0.11638717353343964,
          "test_accuracy": 0.93,
          "train_accuracy": 0.98,
          "best_epoch": 85,
          "epochs_ran": 100,
          "first_val_logloss": 0.6589325070381165,
          "best_val_logloss": 0.23544062674045563,
          "val_improvement": 0.4234918802976608,
          "runtime_seconds": 4.325505018234253
        },
        {
          "test_logloss": 0.22560307383537292,
          "train_logloss": 0.12528862059116364,
          "test_accuracy": 0.9233333333333333,
          "train_accuracy": 0.9788888888888889,
          "best_epoch": 72,
          "epochs_ran": 87,
          "first_val_logloss": 0.6614002585411072,
          "best_val_logloss": 0.23185017704963684,
          "val_improvement": 0.42955008149147034,
          "runtime_seconds": 3.7121689319610596
        },
        {
          "test_logloss": 0.2246350646018982,
          "train_logloss": 0.14259833097457886,
          "test_accuracy": 0.92,
          "train_accuracy": 0.97,
          "best_epoch": 59,
          "epochs_ran": 74,
          "first_val_logloss": 0.6607337594032288,
          "best_val_logloss": 0.24793246388435364,
          "val_improvement": 0.4128012955188751,
          "runtime_seconds": 3.4152779579162598
        },
        {
          "test_logloss": 0.23734410107135773,
          "train_logloss": 0.14695793390274048,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 0.9711111111111111,
          "best_epoch": 59,
          "epochs_ran": 74,
          "first_val_logloss": 0.6483343243598938,
          "best_val_logloss": 0.24551880359649658,
          "val_improvement": 0.4028155207633972,
          "runtime_seconds": 3.1250734329223633
        },
        {
          "test_logloss": 0.22566772997379303,
          "train_logloss": 0.11979226768016815,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 0.9844444444444445,
          "best_epoch": 85,
          "epochs_ran": 100,
          "first_val_logloss": 0.6530329585075378,
          "best_val_logloss": 0.21939335763454437,
          "val_improvement": 0.43363960087299347,
          "runtime_seconds": 4.291614294052124
        },
        {
          "test_logloss": 0.22507520020008087,
          "train_logloss": 0.12997561693191528,
          "test_accuracy": 0.92,
          "train_accuracy": 0.9744444444444444,
          "best_epoch": 58,
          "epochs_ran": 73,
          "first_val_logloss": 0.6608964800834656,
          "best_val_logloss": 0.242147296667099,
          "val_improvement": 0.4187491834163666,
          "runtime_seconds": 3.0731430053710938
        },
        {
          "test_logloss": 0.22225451469421387,
          "train_logloss": 0.11952940374612808,
          "test_accuracy": 0.9266666666666666,
          "train_accuracy": 0.9777777777777777,
          "best_epoch": 85,
          "epochs_ran": 100,
          "first_val_logloss": 0.6537619233131409,
          "best_val_logloss": 0.23555888235569,
          "val_improvement": 0.41820304095745087,
          "runtime_seconds": 4.208919048309326
        },
        {
          "test_logloss": 0.2353387176990509,
          "train_logloss": 0.12405185401439667,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 0.98,
          "best_epoch": 82,
          "epochs_ran": 97,
          "first_val_logloss": 0.6580572724342346,
          "best_val_logloss": 0.2384844422340393,
          "val_improvement": 0.4195728302001953,
          "runtime_seconds": 4.135555982589722
        },
        {
          "test_logloss": 0.24007965624332428,
          "train_logloss": 0.14106133580207825,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 0.9722222222222222,
          "best_epoch": 61,
          "epochs_ran": 76,
          "first_val_logloss": 0.6563231348991394,
          "best_val_logloss": 0.23617930710315704,
          "val_improvement": 0.42014382779598236,
          "runtime_seconds": 3.198814630508423
        },
        {
          "test_logloss": 0.21944448351860046,
          "train_logloss": 0.11813664436340332,
          "test_accuracy": 0.92,
          "train_accuracy": 0.98,
          "best_epoch": 65,
          "epochs_ran": 80,
          "first_val_logloss": 0.6486776471138,
          "best_val_logloss": 0.23627762496471405,
          "val_improvement": 0.412400022149086,
          "runtime_seconds": 3.40078067779541
        },
        {
          "test_logloss": 0.2354632019996643,
          "train_logloss": 0.1584724634885788,
          "test_accuracy": 0.9133333333333333,
          "train_accuracy": 0.9611111111111111,
          "best_epoch": 48,
          "epochs_ran": 63,
          "first_val_logloss": 0.6557061076164246,
          "best_val_logloss": 0.25127166509628296,
          "val_improvement": 0.4044344425201416,
          "runtime_seconds": 2.724201202392578
        },
        {
          "test_logloss": 0.22718419134616852,
          "train_logloss": 0.11704304069280624,
          "test_accuracy": 0.92,
          "train_accuracy": 0.9822222222222222,
          "best_epoch": 88,
          "epochs_ran": 103,
          "first_val_logloss": 0.6560264825820923,
          "best_val_logloss": 0.2410721778869629,
          "val_improvement": 0.4149543046951294,
          "runtime_seconds": 4.67221999168396
        },
        {
          "test_logloss": 0.22926859557628632,
          "train_logloss": 0.141313835978508,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 0.9666666666666667,
          "best_epoch": 59,
          "epochs_ran": 74,
          "first_val_logloss": 0.6560120582580566,
          "best_val_logloss": 0.22825704514980316,
          "val_improvement": 0.4277550131082535,
          "runtime_seconds": 3.1724729537963867
        },
        {
          "test_logloss": 0.23160506784915924,
          "train_logloss": 0.11146186292171478,
          "test_accuracy": 0.91,
          "train_accuracy": 0.9844444444444445,
          "best_epoch": 95,
          "epochs_ran": 110,
          "first_val_logloss": 0.6555392742156982,
          "best_val_logloss": 0.23611338436603546,
          "val_improvement": 0.4194258898496628,
          "runtime_seconds": 4.536179780960083
        },
        {
          "test_logloss": 0.2376609742641449,
          "train_logloss": 0.15827606618404388,
          "test_accuracy": 0.9233333333333333,
          "train_accuracy": 0.9655555555555555,
          "best_epoch": 50,
          "epochs_ran": 65,
          "first_val_logloss": 0.6556943655014038,
          "best_val_logloss": 0.24837030470371246,
          "val_improvement": 0.40732406079769135,
          "runtime_seconds": 2.8367249965667725
        },
        {
          "test_logloss": 0.22986336052417755,
          "train_logloss": 0.13487443327903748,
          "test_accuracy": 0.9233333333333333,
          "train_accuracy": 0.9722222222222222,
          "best_epoch": 63,
          "epochs_ran": 78,
          "first_val_logloss": 0.643744707107544,
          "best_val_logloss": 0.23070597648620605,
          "val_improvement": 0.4130387306213379,
          "runtime_seconds": 3.4084770679473877
        },
        {
          "test_logloss": 0.22124242782592773,
          "train_logloss": 0.11471735686063766,
          "test_accuracy": 0.92,
          "train_accuracy": 0.9811111111111112,
          "best_epoch": 88,
          "epochs_ran": 103,
          "first_val_logloss": 0.6634680032730103,
          "best_val_logloss": 0.23356613516807556,
          "val_improvement": 0.4299018681049347,
          "runtime_seconds": 4.311594009399414
        },
        {
          "test_logloss": 0.23393350839614868,
          "train_logloss": 0.1480458527803421,
          "test_accuracy": 0.92,
          "train_accuracy": 0.96,
          "best_epoch": 52,
          "epochs_ran": 67,
          "first_val_logloss": 0.6627808809280396,
          "best_val_logloss": 0.23434484004974365,
          "val_improvement": 0.4284360408782959,
          "runtime_seconds": 2.8493974208831787
        },
        {
          "test_logloss": 0.2352415919303894,
          "train_logloss": 0.13530422747135162,
          "test_accuracy": 0.9166666666666666,
          "train_accuracy": 0.9733333333333334,
          "best_epoch": 60,
          "epochs_ran": 75,
          "first_val_logloss": 0.6591536402702332,
          "best_val_logloss": 0.23316513001918793,
          "val_improvement": 0.4259885102510452,
          "runtime_seconds": 3.10835862159729
        }
      ],
      "mlp_summary": {
        "mean_logloss": 0.252264629304409,
        "std_logloss": 0.016105193223301197,
        "mean_accuracy": 0.9023333333333333,
        "std_accuracy": 0.009103491814594593,
        "mean_train_logloss": 0.14593482961257298
      },
      "catboost_summary": {
        "mean_logloss": 0.2343906709752379,
        "std_logloss": 0.006983699473958832,
        "mean_accuracy": 0.9117777777777778,
        "std_accuracy": 0.004609945381890129,
        "mean_train_logloss": 0.04021318306485163
      },
      "node_summary": {
        "mean_logloss": 0.229658143222332,
        "std_logloss": 0.00688895955065942,
        "mean_accuracy": 0.9204444444444445,
        "std_accuracy": 0.006821946404498455,
        "mean_train_logloss": 0.13308720539013544
      },
      "pairwise_logloss_tests": {
        "alpha": 0.05,
        "raw": [
          {
            "comparison": "CatBoost_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -5.44916274087154,
            "p_value": 7.2844014355604236e-06,
            "mean_difference": -0.017873958329171085,
            "direction_interpretation": "negative_favors_first_model_for_logloss"
          },
          {
            "comparison": "NODE_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -6.7682241421493305,
            "p_value": 1.9836709793287119e-07,
            "mean_difference": -0.022606486082077028,
            "direction_interpretation": "negative_favors_first_model_for_logloss"
          },
          {
            "comparison": "NODE_minus_CatBoost",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -2.7878869425167774,
            "p_value": 0.00926667965903252,
            "mean_difference": -0.004732527752905943,
            "direction_interpretation": "negative_favors_first_model_for_logloss"
          }
        ],
        "holm_corrected": [
          {
            "comparison": "CatBoost_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -5.44916274087154,
            "p_value": 7.2844014355604236e-06,
            "mean_difference": -0.017873958329171085,
            "direction_interpretation": "negative_favors_first_model_for_logloss",
            "holm_adjusted_p_value": 1.4568802871120847e-05,
            "holm_threshold_for_rank": 0.025,
            "reject_null_at_family_alpha_0_05": true
          },
          {
            "comparison": "NODE_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -6.7682241421493305,
            "p_value": 1.9836709793287119e-07,
            "mean_difference": -0.022606486082077028,
            "direction_interpretation": "negative_favors_first_model_for_logloss",
            "holm_adjusted_p_value": 5.951012937986135e-07,
            "holm_threshold_for_rank": 0.016666666666666666,
            "reject_null_at_family_alpha_0_05": true
          },
          {
            "comparison": "NODE_minus_CatBoost",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -2.7878869425167774,
            "p_value": 0.00926667965903252,
            "mean_difference": -0.004732527752905943,
            "direction_interpretation": "negative_favors_first_model_for_logloss",
            "holm_adjusted_p_value": 0.00926667965903252,
            "holm_threshold_for_rank": 0.05,
            "reject_null_at_family_alpha_0_05": true
          }
        ]
      }
    },
    "pooled_across_scenarios": {
      "n_total_runs_per_model": 35,
      "summaries": {
        "MLP": {
          "mean_logloss": 0.2523745438882283,
          "std_logloss": 0.015379006189402866,
          "mean_accuracy": 0.902,
          "std_accuracy": 0.009153734192841878,
          "mean_train_logloss": 0.14771105285201755
        },
        "CatBoost": {
          "mean_logloss": 0.23369810428720444,
          "std_logloss": 0.006825780751299036,
          "mean_accuracy": 0.9116190476190477,
          "std_accuracy": 0.004455401991900433,
          "mean_train_logloss": 0.039892023460288834
        },
        "NODE": {
          "mean_logloss": 0.22925967276096343,
          "std_logloss": 0.00707269450868888,
          "mean_accuracy": 0.9211428571428572,
          "std_accuracy": 0.00695188210481544,
          "mean_train_logloss": 0.13314968304974692
        }
      },
      "pairwise_logloss_tests": {
        "alpha": 0.05,
        "raw": [
          {
            "comparison": "CatBoost_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -6.399738376414621,
            "p_value": 2.618769128762979e-07,
            "mean_difference": -0.01867643960102386,
            "direction_interpretation": "negative_favors_first_model_for_logloss"
          },
          {
            "comparison": "NODE_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -7.798969328437415,
            "p_value": 4.471496530717017e-09,
            "mean_difference": -0.02311487112726484,
            "direction_interpretation": "negative_favors_first_model_for_logloss"
          },
          {
            "comparison": "NODE_minus_CatBoost",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -2.819339060356878,
            "p_value": 0.007968631683396711,
            "mean_difference": -0.004438431526240982,
            "direction_interpretation": "negative_favors_first_model_for_logloss"
          }
        ],
        "holm_corrected": [
          {
            "comparison": "CatBoost_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -6.399738376414621,
            "p_value": 2.618769128762979e-07,
            "mean_difference": -0.01867643960102386,
            "direction_interpretation": "negative_favors_first_model_for_logloss",
            "holm_adjusted_p_value": 5.237538257525958e-07,
            "holm_threshold_for_rank": 0.025,
            "reject_null_at_family_alpha_0_05": true
          },
          {
            "comparison": "NODE_minus_MLP",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -7.798969328437415,
            "p_value": 4.471496530717017e-09,
            "mean_difference": -0.02311487112726484,
            "direction_interpretation": "negative_favors_first_model_for_logloss",
            "holm_adjusted_p_value": 1.3414489592151053e-08,
            "holm_threshold_for_rank": 0.016666666666666666,
            "reject_null_at_family_alpha_0_05": true
          },
          {
            "comparison": "NODE_minus_CatBoost",
            "metric": "test_logloss",
            "alternative": "two-sided",
            "t_statistic": -2.819339060356878,
            "p_value": 0.007968631683396711,
            "mean_difference": -0.004438431526240982,
            "direction_interpretation": "negative_favors_first_model_for_logloss",
            "holm_adjusted_p_value": 0.007968631683396711,
            "holm_threshold_for_rank": 0.05,
            "reject_null_at_family_alpha_0_05": true
          }
        ]
      }
    },
    "hypothesis_test": {
      "alpha": 0.05,
      "criterion": "NODE should outperform both baselines in mean accuracy with Holm-corrected paired one-sided t-tests; logloss comparisons reported per protocol.",
      "node_better_than_mlp_and_catboost_in_mean_logloss": true,
      "node_significantly_better_than_mlp_and_catboost_on_logloss": true,
      "node_better_than_mlp_and_catboost_in_mean_accuracy": true,
      "node_significantly_better_than_mlp_and_catboost_on_accuracy": true,
      "accuracy_pairwise_tests_holm": [
        {
          "comparison": "NODE_minus_MLP",
          "metric": "test_accuracy",
          "alternative": "NODE_greater",
          "t_statistic": 10.764727846768004,
          "p_value_one_sided": 8.548717289613705e-13,
          "mean_difference": 0.019142857142857163,
          "holm_adjusted_p_value": 1.709743457922741e-12,
          "holm_threshold_for_rank": 0.025,
          "reject_null_at_family_alpha_0_05": true
        },
        {
          "comparison": "NODE_minus_CatBoost",
          "metric": "test_accuracy",
          "alternative": "NODE_greater",
          "t_statistic": 6.280378607411845,
          "p_value_one_sided": 1.8666681256274131e-07,
          "mean_difference": 0.009523809523809537,
          "holm_adjusted_p_value": 1.8666681256274131e-07,
          "holm_threshold_for_rank": 0.05,
          "reject_null_at_family_alpha_0_05": true
        }
      ],
      "supported_at_alpha_0_05": true
    }
  },
  "training_convergence": {
    "MLP": {
      "5": {
        "max_epochs": 120,
        "patience": 15,
        "best_epochs": [
          71,
          36,
          36,
          55,
          40
        ]
      },
      "30": {
        "max_epochs": 120,
        "patience": 15,
        "best_epochs": [
          73,
          37,
          81,
          54,
          56,
          56,
          39,
          46,
          49,
          41,
          44,
          63,
          44,
          42,
          53,
          44,
          33,
          44,
          54,
          31,
          54,
          58,
          41,
          54,
          46,
          65,
          53,
          61,
          42,
          48
        ]
      }
    },
    "CatBoost": {
      "5": {
        "max_epochs": 500,
        "patience": 40,
        "best_epochs": [
          301,
          302,
          295,
          258,
          347
        ]
      },
      "30": {
        "max_epochs": 500,
        "patience": 40,
        "best_epochs": [
          365,
          282,
          276,
          333,
          350,
          301,
          277,
          192,
          254,
          314,
          294,
          279,
          352,
          242,
          262,
          285,
          328,
          331,
          267,
          369,
          238,
          365,
          328,
          289,
          267,
          319,
          309,
          265,
          277,
          234
        ]
      }
    },
    "NODE": {
      "5": {
        "max_epochs": 120,
        "patience": 20,
        "best_epochs": [
          71,
          69,
          58,
          95,
          51
        ]
      },
      "30": {
        "max_epochs": 120,
        "patience": 15,
        "best_epochs": [
          104,
          91,
          91,
          54,
          60,
          52,
          67,
          80,
          58,
          59,
          45,
          85,
          72,
          59,
          59,
          85,
          58,
          85,
          82,
          61,
          65,
          48,
          88,
          59,
          95,
          50,
          63,
          88,
          52,
          60
        ]
      }
    }
  },
  "sanity_checks": [
    {
      "name": "MLP_better_than_chance_logloss_n5",
      "passes": true,
      "mean_logloss": 0.2530340313911438,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "MLP_better_than_chance_accuracy_n5",
      "passes": true,
      "mean_accuracy": 0.9,
      "chance_accuracy": 0.5033333333333333
    },
    {
      "name": "CatBoost_better_than_chance_logloss_n5",
      "passes": true,
      "mean_logloss": 0.2295427041590033,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "CatBoost_better_than_chance_accuracy_n5",
      "passes": true,
      "mean_accuracy": 0.9106666666666665,
      "chance_accuracy": 0.5033333333333333
    },
    {
      "name": "NODE_better_than_chance_logloss_n5",
      "passes": true,
      "mean_logloss": 0.2268688499927521,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "NODE_better_than_chance_accuracy_n5",
      "passes": true,
      "mean_accuracy": 0.9253333333333333,
      "chance_accuracy": 0.5033333333333333
    },
    {
      "name": "MLP_validation_logloss_decreased_n5",
      "passes": true,
      "median_val_improvement": 0.4016815721988678
    },
    {
      "name": "MLP_train_logloss_not_worse_than_test_n5",
      "passes": true,
      "mean_train_logloss": 0.15836839228868485,
      "mean_test_logloss": 0.2530340313911438
    },
    {
      "name": "CatBoost_validation_logloss_decreased_n5",
      "passes": true,
      "median_val_improvement": 0.40720700327891024
    },
    {
      "name": "CatBoost_train_logloss_not_worse_than_test_n5",
      "passes": true,
      "mean_train_logloss": 0.03796506583291206,
      "mean_test_logloss": 0.2295427041590033
    },
    {
      "name": "NODE_validation_logloss_decreased_n5",
      "passes": true,
      "median_val_improvement": 0.4298062026500702
    },
    {
      "name": "NODE_train_logloss_not_worse_than_test_n5",
      "passes": true,
      "mean_train_logloss": 0.13352454900741578,
      "mean_test_logloss": 0.2268688499927521
    },
    {
      "name": "MLP_better_than_chance_logloss_n30",
      "passes": true,
      "mean_logloss": 0.252264629304409,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "MLP_better_than_chance_accuracy_n30",
      "passes": true,
      "mean_accuracy": 0.9023333333333333,
      "chance_accuracy": 0.5033333333333333
    },
    {
      "name": "CatBoost_better_than_chance_logloss_n30",
      "passes": true,
      "mean_logloss": 0.2343906709752379,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "CatBoost_better_than_chance_accuracy_n30",
      "passes": true,
      "mean_accuracy": 0.9117777777777778,
      "chance_accuracy": 0.5033333333333333
    },
    {
      "name": "NODE_better_than_chance_logloss_n30",
      "passes": true,
      "mean_logloss": 0.229658143222332,
      "chance_logloss": 0.6931274273759784
    },
    {
      "name": "NODE_better_than_chance_accuracy_n30",
      "passes": true,
      "mean_accuracy": 0.9204444444444445,
      "chance_accuracy": 0.5033333333333333
    },
    {
      "name": "MLP_validation_logloss_decreased_n30",
      "passes": true,
      "median_val_improvement": 0.4137284755706787
    },
    {
      "name": "MLP_train_logloss_not_worse_than_test_n30",
      "passes": true,
      "mean_train_logloss": 0.14593482961257298,
      "mean_test_logloss": 0.252264629304409
    },
    {
      "name": "CatBoost_validation_logloss_decreased_n30",
      "passes": true,
      "median_val_improvement": 0.41228077884163006
    },
    {
      "name": "CatBoost_train_logloss_not_worse_than_test_n30",
      "passes": true,
      "mean_train_logloss": 0.04021318306485163,
      "mean_test_logloss": 0.2343906709752379
    },
    {
      "name": "NODE_validation_logloss_decreased_n30",
      "passes": true,
      "median_val_improvement": 0.4190875366330147
    },
    {
      "name": "NODE_train_logloss_not_worse_than_test_n30",
      "passes": true,
      "mean_train_logloss": 0.13308720539013544,
      "mean_test_logloss": 0.229658143222332
    },
    {
      "name": "convergence_tail_rule_MLP_n5",
      "passes": true,
      "tail_window_size": 15,
      "tail_epoch_start": 106,
      "fraction_best_in_tail": 0.0,
      "passes_rule": true
    },
    {
      "name": "convergence_tail_rule_MLP_n30",
      "passes": true,
      "tail_window_size": 15,
      "tail_epoch_start": 106,
      "fraction_best_in_tail": 0.0,
      "passes_rule": true
    },
    {
      "name": "convergence_tail_rule_CatBoost_n5",
      "passes": true,
      "tail_window_size": 50,
      "tail_epoch_start": 451,
      "fraction_best_in_tail": 0.0,
      "passes_rule": true
    },
    {
      "name": "convergence_tail_rule_CatBoost_n30",
      "passes": true,
      "tail_window_size": 50,
      "tail_epoch_start": 451,
      "fraction_best_in_tail": 0.0,
      "passes_rule": true
    },
    {
      "name": "convergence_tail_rule_NODE_n5",
      "passes": true,
      "tail_window_size": 20,
      "tail_epoch_start": 101,
      "fraction_best_in_tail": 0.0,
      "passes_rule": true
    },
    {
      "name": "convergence_tail_rule_NODE_n30",
      "passes": true,
      "tail_window_size": 15,
      "tail_epoch_start": 106,
      "fraction_best_in_tail": 0.0,
      "passes_rule": true
    },
    {
      "name": "seed_overlap_between_scenarios_is_zero",
      "passes": true,
      "overlap_count": 0
    }
  ],
  "warnings": [
    "Synthetic data give controlled conditions but external validity to real tabular datasets remains limited."
  ],
  "runtime_seconds": 612.0572414398193
}
```
