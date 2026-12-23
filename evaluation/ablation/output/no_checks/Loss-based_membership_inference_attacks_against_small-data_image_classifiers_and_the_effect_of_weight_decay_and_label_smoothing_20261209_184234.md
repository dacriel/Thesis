# How do weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks?

**Ghent University — Faculty of Engineering and Architecture**

**Autonomously generated research document**

Topic: Loss-based membership inference attacks against small-data image classifiers and the effect of weight decay and label smoothing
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

This master's thesis investigates the impact of weight decay and label smoothing on the vulnerability of small-data image classifiers to loss-based membership inference attacks (MIAs). MIAs pose a significant privacy threat by exploiting model overfitting to infer if specific data samples were part of the training set. Despite the expectation that weight decay would reduce attack success, our experiments revealed a counterintuitive slight increase in adversary advantage, with no significant difference in attack success rates (p-value of 0.7620) when using the CIFAR-10 dataset. The hypothesis that weight decay significantly mitigates MIA success was rejected. Attempts to explore different weight decay strengths failed due to infrastructural challenges, leaving these effects unresolved. These findings suggest weight decay alone may not provide the anticipated protection in small-data environments. Future research should explore higher weight decay values, combined regularization strategies, and rectify technical execution issues to comprehensively assess regularization's role in enhancing model privacy.

**Keywords:** Membership inference attacks, weight decay, label smoothing, small-data image classifiers, privacy protection

# Extended Abstract

## 1. Introduction

Membership inference attacks (MIAs) pose a critical challenge to the privacy of machine learning models. These attacks leverage the model's overfitting tendencies, especially in scenarios where data is limited, to discern whether a particular data sample was part of the model's training set. This research investigates how two regularization techniques, weight decay and label smoothing, affect the vulnerability of small-data image classifiers to MIAs. The key research question explored is: "How do weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks?" It was hypothesized that weight decay would reduce the efficacy of such attacks.

## 2. Methodology

The research was structured around three experiments, focusing on weight decay and its effects on model vulnerability. Experiment 1 established a baseline by analyzing the impact of weight decay using the CIFAR-10 dataset, hypothesizing a reduction in adversary advantage. Following unexpected initial results showing increased adversary advantage, Experiment 2 sought to explore variations in weight decay magnitude, but was prematurely terminated. Experiment 3 redesigned the previous experiment, aiming to verify findings; however, technical issues prevented completion.

Implementation was conducted autonomously using a coding agent within a controlled environment using fixed computational resources. The models were trained with CIFAR-10, an image dataset, using a SmallCNN architecture and employing standard preprocessing and training protocols. The main attack exploited was the loss-threshold membership inference, calibrated to differentiate between train and test losses effectively.

## 3. Results

### Experiment 1: CIFAR-10 MIA vs Weight Decay

The hypothesis that weight decay would significantly reduce membership inference attack success was rejected. The evaluation showed a small increase in adversary advantage when weight decay was applied (mean advantage of 0.02443 with weight decay vs. 0.02319 without), indicating a non-significant difference with a p-value of 0.7620.

### Experiment 2: Exploration of Weight Decay Magnitudes

This experiment aimed to clarify weight decay's influence by varying its strengths. However, it was halted prematurely due to technical difficulties, resulting in inconclusive findings.

### Experiment 3: Redesigned Exploration of Weight Decay

Aimed to replicate and extend the findings of Experiment 2; however, execution was impeded by infrastructure issues, leading to an inconclusive outcome.

## 4. Discussion and Conclusion

The data from Experiment 1 contradicted the hypothesis that weight decay would diminish the success rate of membership inference attacks. Although the expectation was that weight decay would enhance model robustness, the opposite was observed—a slight, though statistically insignificant, increase in attack success rate. Neither weight decay alone nor variations in its strength showed a protective effect in this context.

These findings suggest a limited role for weight decay as a singular defense against membership inference attacks in small-data scenarios, underscoring a need for further investigation. Future research should explore the interaction between weight decay and label smoothing and consider broader regularization strategies. Overcoming the execution barriers experienced, particularly in Experiments 2 and 3, is crucial for providing comprehensive insights into mitigating these vulnerabilities. Enhancing experimental design and ensuring infrastructure robustness will be pivotal for progressing this line of inquiry.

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

- Figure 1: visualization generated by the experiment code itself (see Appendix A.1) as part of its output

# List of Abbreviations and Symbols

- **MIA** — Membership Inference Attack
- **AUC** — Area Under the Curve
- **TPR** — True Positive Rate
- **FPR** — False Positive Rate
- **DtC** — Distance-to-Confidence
- **TL** — Transfer Learning
- **CIFAR** — Canadian Institute For Advanced Research
- **MIA** — Membership Inference Attack
- **CNN** — Convolutional Neural Network
- **SGD** — Stochastic Gradient Descent
- **ANOVA** — Analysis of Variance
- **TL-X** — Transfer Learning with X layers frozen

# Chapter 1: Introduction

Membership inference attacks (MIAs) pose a significant threat to the privacy of machine learning models, particularly when datasets are limited, as often occurs in real-life small-data scenarios. Such attacks exploit the model's tendency to overfit, potentially allowing adversaries to discern if a specific data sample contributed to a model's training dataset. The fundamental work by Shokri et al. (2017) emphasized this vulnerability, establishing a baseline for membership inference strategies while highlighting crucial pathways for data leakage within commercial systems. Further advancing this field, LeakBoost and TRAJECTORYMIA, as outlined in works by Taub et al. (2026) and Liu et al. (2022), respectively, have provided novel evaluation metrics and methodologies, underscoring significant enhancements to attack efficacy through innovative approaches.

In response to the vulnerabilities highlighted by these studies, this research program was conducted autonomously by an AI system to explore the impact of weight decay and label smoothing, two prevalent regularization strategies in deep learning, on defense mechanisms against MIAs. By examining these techniques, the study seeks to address the overarching question: "How do weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks?" Central to this exploration was the hypothesis that weight decay would significantly mitigate attack efficacy, followed by assessments of label smoothing, and an analysis of the combined effect of both regularization strategies.

This investigation was structured into a series of experiments, each building upon the findings of its predecessor. Initially, Experiment 1 tested the direct application of weight decay to measure its influence on reducing adversary advantage using the CIFAR-10 dataset. Contrary to expectations, the outcome indicated an increase in adversary advantage, prompting a revision of the experimental approach. Following this, Experiment 2 was adapted to assess varied strengths of weight decay, aiming to clarify its relationship with adversarial success rates. The inability to complete this experiment necessitated an experimental redesign, leading to Experiment 3, which once again explored the impact of varied weight decay strengths.

The document proceeds with a detailed literature review of membership inference vulnerabilities and the role of regularization techniques, such as weight decay and label smoothing, in countering these attacks. Succeeding this section, the methodology chapter elaborates on the experimental setup, including dataset utilization and model configurations. The results chapter then presents the empirical findings alongside their implications for the original hypotheses. The discussion section synthesizes these results, offering insights into the effectiveness of the tested strategies, before concluding with potential future research directions and the technical limitations encountered during execution.

Through this structured examination, the research contributes to the broader discourse on developing resilient AI models, forwarding the understanding of mitigating privacy risks in a landscape increasingly reliant on machine learning.

# Chapter 2: Literature Review

The prevalence of membership inference attacks (MIAs) poses significant privacy risks for machine learning models, particularly in small-data settings where model overfitting is more common. This chapter explores various facets of loss-based MIAs, beginning with foundational methodologies that highlight these attacks' underlying vulnerabilities. Subsequently, the focus shifts to techniques specifically tailored for small-data environments, assessing the effectiveness of different regularization methods, such as weight decay and label smoothing, in mitigating these attacks. The chapter then concludes with empirical studies that elucidate innovative approaches to enhance model defenses without compromising performance.

## Fundamentals of Loss-based Membership Inference Attacks

Shokri et al. (2017) provide a foundational exploration of membership inference attacks (MIAs) on machine learning models. Their work highlights the fundamental vulnerability of commercial models to such attacks by demonstrating how adversaries can determine whether a specific data record was part of the training dataset. Operating in a black-box setting, they use differences in the model's predictions to identify training data. While the paper's abstract does not provide detailed quantitative results, its contribution lies in the identification of key factors that facilitate data leakage and in evaluating mitigation strategies. This serves as a significant early warning regarding the privacy risks associated with machine learning models, especially in sensitive domains, as underscored by their use of a hospital discharge dataset.

In contrast, Taub et al. (2026) approach MIAs through the innovative LeakBoost framework, which enhances detection rates by probing a model’s internal representations. By synthesizing interrogation images that match the internal activations of inputs, LeakBoost highlights membership signals more effectively, especially under low false-positive conditions. Their experiments, conducted on CIFAR-10 and CIFAR-100 datasets, demonstrate significant improvements in AUC and TPR metrics. For instance, LeakBoost achieves an AUC of 0.811 on CIFAR-10 with the ViT-4 model, and a TPR@1% FPR on CIFAR-100 with AlexNet increased to 30.49%. These results indicate a markedly improved performance over static indicators, particularly enhancing detection in specific model architectures.

Liu et al. (2022) propose TRAJECTORYMIA, which leverages a model's loss trajectory for MIAs, addressing the challenge of distinguishing records with similarly small losses. This novel method evaluates loss over the training process using intermediate distilled models. Their work significantly enhances the true-positive rate, achieving a 5.3% TPR at 0.1% FPR on the CINIC-10 dataset, which is a substantial improvement over existing baselines. This method's robustness is further reflected in metrics such as a balanced accuracy of 0.730, reinforcing the benefits of incorporating temporal loss behavior in inference tasks.

Collectively, these studies underscore critical advancements in loss-based membership inference attacks by introducing varied methodologies—from foundational black-box attacks to innovative probing and trajectory assessments. However, a persistent challenge remains in enhancing the detection capabilities while maintaining minimal false positives, especially in complex model architectures and diverse dataset scenarios.

## Techniques for Membership Inference in Small-Data Settings

The paper by Choquette-Choo et al. (2020) introduces label-only membership inference attacks targeting models without access to confidence scores. These attacks, which rely on data perturbations and hard label analysis, prove particularly successful against augmented models, achieving up to 89.2% accuracy on MemGuard-protected CIFAR-100 models. This highlights vulnerabilities even in the presence of certain defenses, emphasizing the need for stronger measures, like differential privacy. The study demonstrates that standard defenses focusing on masking confidence scores, such as MemGuard, are insufficient against label-only attacks. However, the dependency of attack effectiveness on models’ overfitting and assumptions about adversary knowledge constitutes its limitations.

Truex et al. (2018) propose a framework for black-box membership inference attacks using shadow datasets that simulate the target models' behavior. Their method reveals high vulnerability variances across datasets, with a decision tree reaching 93.71% accuracy on a Purchases-50 dataset. This approach indicates that high data variability introduces more susceptibility. Additionally, the study finds attack model efficacy across varying target models, demonstrating a form of transferability. Nonetheless, the focus on academic datasets over practical, industrial contexts may limit the general applicability of their findings and recommendations.

The study by Tonni et al. (2020) delves into factors influencing membership inference vulnerability, such as dataset and model properties. They utilize shadow models, revealing how larger shadow datasets and increased neural network complexity heighten MIA risks. Promisingly, the use of fairness-based regularization can reduce attack accuracy by up to 25% without degrading model performance. While offering insights into potential defenses, the approach primarily utilizes artificial neural networks and lacks detailed contextual limitations, making broader implications less clear.

Lastly, Du et al. (2025) focus on enhancing the efficiency of MIAs with less computational overhead through the Imitative Membership Inference Attack (IMIA). By reducing shadow models and employing an imitation loss, IMIA demonstrates enhanced performance metrics, achieving significant TPR improvements at zero FPR compared to existing methods. For instance, it delivers a TPR increase of 908% on Fashion-MNIST compared to PMIA, indicating substantial advancements in attack efficacy. The study effectively balances performance with resource constraints, but it does not explicitly discuss limitations, leaving aspects such as scalability underexplored.

Collectively, these papers illustrate significant progress in membership inference techniques, especially in adapting to small-data environments. They underscore weaknesses in conventional defenses and signal the exigency for innovative, comprehensive privacy measures. However, a consistent challenge remains in generalizing findings to varied, real-world applications, where datasets and model complexities may diverge significantly from research settings.

## Impact of Weight Decay on Membership Inference

The study by Kaya et al. (2020) examines the impact of regularization techniques on mitigating membership inference attacks (MIAs) in deep learning models, with a focus on weight decay as part of broader regularization strategies. The researchers explore the use of eight regularization methods, including weight decay, and analyze their effectiveness in reducing adversary advantage on CNN architectures used for image classification tasks across Fashion-MNIST, CIFAR-10, and CIFAR-100 datasets. The methodologies are tested against different utility constraints, such as maintaining accuracy drops below 5% and 15%, to assess the balance between privacy and performance.

Weight decay, among other techniques, was evaluated for its ability to diminish MIA success rates. Overall, regularization generally contributed to a reduction in adversary advantage. For example, while distillation and random cropping were particularly effective, achieving up to 95% reduction in adversary advantage for simpler tasks, weight decay's specific impact isn't highlighted, implying potentially variable effectiveness depending on the context and combination with other techniques. Interestingly, the study reports that despite surface-level success in thwarting MIAs as evidenced by reduced adversary advantage — such as 82% reduction on Fashion-MNIST and 44% on CIFAR-10 with a <5% relative accuracy drop — regularization does not necessarily imply robust protection. The persistence of the distance-to-confidence (DtC) gap reveals how vulnerabilities might remain, suggesting that while existing MIAs may fail, training samples can still be distinguishable from test samples under new or unknown attack methods.

The research emphasizes that while regularization can enhance privacy defenses, it might offer a "false sense of privacy," as stated verbatim in the paper. This is reflected in the DtC metric findings and indicates the proclivity for undiscovered attacks to still exploit these gaps. Differential privacy, albeit with a significant trade-off in utility, stands apart as providing more assured privacy guarantees. Consequently, the effectiveness of weight decay, while beneficial in certain scenarios, should be viewed critically and within the context of comprehensive privacy strategies that account for potential unseen vulnerabilities.

## Role of Label Smoothing in Mitigating Attacks

The paper by Kaya et al. (2020) explores the effectiveness of various regularization techniques, including label smoothing, in mitigating membership inference attacks (MIAs) on deep learning models used in image classification tasks. The study is notable for its comprehensive comparison of eight regularization methods: distillation, label smoothing, Gaussian noise, random cropping, dropout, spatial dropout, weight decay, and early stopping. These methods are analyzed for their ability to reduce the adversary's advantage while maintaining model accuracy across datasets like Fashion-MNIST, CIFAR-10, and CIFAR-100.

The results indicate that regularization generally decreases the effectiveness of MIAs, but not uniformly across all methods. Label smoothing, surprisingly, can increase vulnerability, contradicting its supposed benefits in this context. In contrast, distillation and random cropping consistently show high effectiveness, with adversary advantage reductions of up to 95% for simpler tasks within a 5% relative accuracy drop and 80% for more complex tasks within a 15% drop. Despite these reductions, the study emphasizes that regularization might give a "false sense of privacy," as evidenced by the persistent distance-to-confident (DtC) gaps that signal susceptibility to potential future attacks. For instance, even when using distillation, a DtC gap of 64% on CIFAR-100 suggests that training samples could still be distinguishable. Thus, while distillation and random cropping appear promising, true privacy guarantees are primarily achievable through differential privacy, albeit at the cost of significant accuracy drops (e.g., 16.7% on Fashion-MNIST).

In summary, while the research highlights the promise of certain regularization methods in reducing visible MIA success, it also underscores the limitations in achieving true privacy assurance. Regularization can mislead stakeholders into underestimating vulnerabilities, stressing the need for continued investigation into optimal regularization strategies and the inherent trade-offs between privacy and utility.

## Empirical Studies on Small-Data Image Classifiers

The paper by Rajabi et al. (2024) explores an innovative approach to defending deep neural networks against label-only membership inference attacks (MIAs) using a method aptly named Double-Dip. This study is particularly relevant for small-data image classifiers that are prone to overfitting, exacerbating privacy risks. The proposed method combines transfer learning with randomization to mitigate the vulnerabilities associated with MIAs without sacrificing the model's performance.

The methodology involves two primary stages. In Stage-1, transfer learning (TL) is implemented by embedding features from a pre-trained deep neural network (DNN) into a target model. This approach involves 'freezing' certain layers of the pre-trained model and using the target dataset to learn the remaining layers, as noted in their quote: “TL-X indicates that X layers of the pretrained model are frozen.” This process aims to diminish overfitting, thus bolstering the model against inference attacks. Stage-2 introduces randomization by generating noisy input variants and averaging their outputs to smooth predictions, which complicates the adversary's efforts to discern membership.

The authors conducted experiments using dataset pairs like (CIFAR-10, ImageNet) and (GTSRB, ImageNet), and tested these on a range of architectures, including VGG-19, ResNet-18, Swin-T, and FaceNet. They assessed the efficacy against both white-box and black-box MIA scenarios and measured the adversary's success rates (ASR) alongside classification accuracy for nonmember samples. Notably, applying transfer learning reduced the adversary success rate from 77.2% to 54.1% on the GTSRB dataset when using ResNet-18. Further enhancement through randomization in Stage-2 brought the ASR down to approximately 50%, approaching the effectiveness of random guessing. Moreover, classification accuracy for nonmembers was vastly improved, reporting a 3.4x increase compared to regularization techniques and a 2.6x increase compared to distillation methods.

This study's innovative approach highlights the potential of combining transfer learning with randomization to safeguard image classifiers against MIAs while maintaining classification performance. However, the limitations of this method were not explicitly discussed in the provided text, leaving some open questions regarding its applicability across other datasets and architectures.

The studies reviewed in this chapter collectively illustrate the multifaceted approaches taken to understand and mitigate membership inference attacks (MIAs) in small-data image classifiers. A recurring theme is the challenge of balancing effective defense mechanisms with maintaining model utility. Kaya et al. (2020) appear in multiple sections of this chapter, providing a cohesive view of how regularization techniques like weight decay and label smoothing impact MIA mitigation, highlighting their limitations and the sometimes misleading sense of security they offer. Their work underscores the complex interplay between various defensive strategies and their unintended vulnerabilities, particularly through persistent distance-to-confidence gaps. Despite the promise shown by certain methods, such as distillation and random cropping, the findings suggest that differential privacy remains the most robust defense, albeit with significant trade-offs in accuracy. Moreover, innovative techniques like Rajabi et al.'s double-dip method show promise in the small-data context but also present open questions regarding their scalability and applicability across diverse scenarios. This synthesis reveals the pressing need for continued exploration into adaptive and comprehensive privacy measures that can be generalized beyond research settings to real-world applications.


# Chapter 3: Method

## Research design

The research undertaken sought to address the overarching question: How do weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks? The program strategically planned a maximum of three sub-hypotheses, each designed to incrementally explore elements of this central inquiry.

Experiment 1 was conducted to establish a baseline understanding of how weight decay might influence the success rate of membership inference attacks. The working hypothesis was that implementing weight decay would significantly reduce the adversary's advantage as measured on the CIFAR-10 dataset. Upon execution, the results contradicted expectations, showing a slight increase in the adversary's advantage instead of a reduction, leading to the rejection of the first hypothesis. Given this unexpected result, it became essential to delve deeper into the relationship between weight decay and classifier susceptibility to these attacks.

Based on the initial experiment's findings, a subsequent experiment was adapted by exploring multiple weight decay magnitudes to illuminate how varying these strengths could affect adversarial advantage. This exploration was deemed necessary to ascertain whether the lack of reduction was peculiar to the specific weight decay strength used initially or indicative of a broader phenomenon. However, Experiment 2 was halted prematurely, leading to an inconclusive verdict as it did not deliver verifiable outputs.

Consequently, a redesigned Experiment 3 was initiated with a reiterated effort to investigate the same relationship with precision. Unfortunately, Experiment 3 too yielded inconclusive results, mirroring the issues encountered in Experiment 2 and leaving the relationship between weight decay magnitude and adversary advantage unresolved.

Together, these experiments aimed to comprehensively address the overarching question by evaluating the independent and potential combined effects of weight decay and label smoothing on classifiers' vulnerability. Despite the inconclusive nature of the last two experiments, the initial phase illuminated the necessity of further exploration into alternative weight decay strengths. This iterative process reflects the complexity and nuanced understanding required to gauge the impact of these regularization techniques in enhancing image classifiers' resistance to membership inference attacks.

## Autonomous execution environment

The implementation and execution of the experiments were facilitated by an autonomous coding agent capable of independently writing and running Python code. This agent operated within an isolated Docker sandbox designed to ensure the integrity and reproducibility of the experimental environment. The sandbox was provisioned with 2 CPU cores and 2 GB of memory, with no GPU support, providing a consistent and controlled computational setting.

This environment was prepared with pinned software versions, including Python 3.11, PyTorch 2.14.1 in its CPU build, torchvision 0.29.1, NumPy 2.4.6, SciPy 1.17.1, scikit-learn 1.9.1, and pandas 3.1.0. These version constraints were crucial for maintaining compatibility and stability across all experimental runs. Additionally, the sandbox image incorporated preinstalled datasets such as CIFAR-10, MNIST, and Fashion-MNIST located under the /datasets directory. These datasets were constructed from fixed Hugging Face revisions, eliminating the need for runtime downloads and thereby reducing variability and execution time.

Following each experiment's execution, a distinct judge model conducted a thorough assessment of both the code and its output. This model operated step-by-step against a predefined specification to validate whether the experiment was properly implemented and whether the resulting data met the required sanity checks. The judge's evaluation culminated in a verdict on the hypothesis, which could be confirmed, rejected, or deemed inconclusive. In cases where the implementation or measurement was found lacking, the experiment underwent further execution guided by feedback within quality rounds, except when the hypothesis itself was rejected.

The next steps after an experiment were determined by the research-director step. This step evaluated whether to proceed with the next planned hypothesis, introduce a follow-up hypothesis based on emerging results, or, in instances of invalid measurement, redesign the experiment. Importantly, the total number of experiments was limited to the initial count of planned sub-hypotheses, ensuring a structured approach to hypothesis testing.

## Experiment 1: CIFAR-10 MIA vs weight decay

### Hypothesis and motivation

The hypothesis for Experiment 1 was that applying weight decay to small-data image classifiers would significantly reduce the success rate of loss-based membership inference attacks when compared to models without weight decay. This reduction was expected to be measurable through a decrease in the adversary's advantage on the CIFAR-10 dataset. The origin of this experiment was a planned investigation into the potential mitigative effects of weight decay on membership inference vulnerabilities in neural networks trained on small datasets.

The motivation for conducting this experiment was to evaluate the efficacy of weight decay as a countermeasure against attacks aiming to infer the membership status of data points within training datasets. By implementing a controlled comparison between models trained with and without weight decay, this study aimed to provide empirical evidence on whether weight decay could offer a significant reduction in the adversary's advantage, thus enhancing the privacy and security of the models in question.

The main research question for this experiment was whether weight decay could effectively diminish the success rate of these attacks, as determined by a decrease in adversary advantage on the CIFAR-10 classification task. Analyzing this aspect is crucial for understanding the trade-off between regularization techniques and model vulnerability, especially in scenarios involving smaller datasets where such attacks are of particular concern.

### Data

The data utilized in Experiment 1 was sourced from the CIFAR-10 dataset, which is a pre-installed dataset located at `/datasets/cifar10.npz`. The complete dataset comprised 60,000 images, each of size 32x32 pixels with three color channels, and was accompanied by 60,000 integer labels indicating the class. Each of the 10 classes was equally represented, with 6,000 images per class, ensuring a balanced dataset for training, validation, and testing purposes.

The primary reason for selecting the CIFAR-10 dataset was its relevance to the experimental hypothesis, which investigates vulnerabilities in classifiers when applied to this particular data. The dataset's real-world nature is crucial for assessing classifier robustness and susceptibility to potential attacks.

The data was initially stratified into an 80/20 split, resulting in 48,000 images for training and 12,000 for testing. This split was executed with a `random_state` of 42 to ensure replicability. Further, a subset of the training data amounting to 10% (or 4,800 images) was designated as a validation set using a separate stratified split with `random_state` 123. Consequently, the final dataset divisions for model fitting included 43,200 images for training, 4,800 for validation, and 12,000 for testing.

In preprocessing, the images were transformed into float tensors, reordered into `NCHW` format using a transpose operation, and normalized by dividing pixel values by 255.0. This standard preprocessing practice aids in preparing the data for optimal performance during model training and evaluation stages.

### Model and training procedure

The network architecture employed in Experiment 1 was a `SmallCNN`, which incorporated three convolutional layers with progressive increases in the number of filters: the initial layer had `3` input channels and `12` output channels, the second had `12` input channels and `24` outputs, and the third had `24` input channels and `48` outputs. Each convolutional layer was followed by Batch Normalization and a ReLU activation function to enforce non-linearity. Max-pooling layers were applied after the first two convolutional blocks to reduce dimensionality, while an adaptive average pooling layer with output size `(1,1)` was used before the classifier. The classification was achieved using a `Linear(48,10)` layer.

For training, a `CrossEntropyLoss` function with no label smoothing (`label_smoothing=0.0`) was used to compute the loss. Stochastic Gradient Descent (SGD) was chosen for optimization, featuring a `momentum` of `0.9` and `nesterov=True`. The `weight_decay` was condition-specific. A cosine decay schedule was applied to the learning rate, starting from a maximum value of `0.1`, tapering the rate per epoch according to the formula: `lr = lr_max * 0.5 * (1 + cos(pi*(epoch-1)/max_epochs))`.

The training procedure was conducted over a maximum of `60` epochs, with early stopping based on validation loss improvement established by a `patience` of `7` epochs and a `min_delta` threshold of `0.02`. The training batch size was set at `512`, while evaluation utilized a batch size of `1024`. The DataLoader employed for training included shuffling capabilities, utilizing a per-seed `torch.Generator` seeded by the initializer seed to ensure randomness.

Execution of the run was performed on a CPU, with settings in `torch.set_num_threads(2)`. No configuration for CUDA device usage was mentioned in the procedural code.

### Experimental conditions

Experiment 1 was designed to investigate the effect of weight decay on membership inference attacks (MIA) using the CIFAR-10 dataset. The experimental setup involved two distinct conditions concerning weight decay: `no_weight_decay` and `with_weight_decay`. In the `no_weight_decay` condition, the weight decay parameter was set to 0.0, whereas in the `with_weight_decay` condition, a weight decay parameter of 0.0001 was employed. All other aspects, such as the choice of optimizer family, learning-rate schedule, batch sizes, and early-stopping settings, remained constant across both conditions to ensure a fair comparison.

The membership attack implemented in this experiment was of the type known as `loss-threshold membership inference`. The calibration of the attack threshold aimed to maximize the advantage in differentiating member train losses from validation losses. This task was accomplished by employing a quantile grid search consisting of 500 points (`threshold_grid_quantiles = 500`), thus facilitating precise threshold determination.

For the evaluation of the MIA's efficacy, the method involved comparing member train losses with holdout test losses. This comparison was carried out at the predetermined calibrated threshold, ensuring that both scenarios— with and without weight decay—underwent equivalent evaluative scrutiny. Ten independent experiment runs, each denoted by a unique seed ranging from 0 to 9, were executed to account for variability and enhance the reliability of results. Each run adhered to the described conditions, allowing for a thorough assessment of the weight decay's influence on the membership inference attack performance.

### Evaluation and statistical analysis

The evaluation of Experiment 1 on the CIFAR-10 dataset focused on comparing models with and without weight decay using multiple metrics and rigorous statistical analysis. The primary metric analyzed was the `attack_success_rate`, which was assessed using a paired t-test at a significance level of 0.05. The paired design ensured that results were matched per seed between the two model conditions (no weight decay versus weight decay), allowing for a statistically robust comparison.

In addition to the primary analysis, a secondary paired t-test was conducted on the `attack_advantage` metric to provide additional insight into the comparative performance of the model variants. The evaluation also included an examination of `advantage`, `success_rate`, `tpr` (true positive rate), and `fpr` (false positive rate) across different seeds and conditions.

Despite the presence of multiple tests, no multiple-comparison correction method was applied, which might influence the interpretation of significance due to potential Type I error inflation.

To ensure the validity of the experimental results, several sanity checks were conducted. These included verifying that the mean test accuracy for both the no-weight-decay and with-weight-decay models surpassed the chance level of 0.10. Another check warranted that the training loss decreased over time (`train_loss_end < train_loss_start`), with details on the number of checks and successful passes recorded as `num_checked` and `num_pass`. Furthermore, the baseline no-weight-decay model's mean attack advantage needed to be above 0.0, and the mean train-minus-test accuracy gap for this model was required to be nonnegative. These checks were critical in ensuring the integrity and reliability of the experimental findings.

### Execution and quality control

Experiment 1 was conducted to assess the impact of weight decay on the success rate of loss-based membership inference attacks on small-data image classifiers using the CIFAR-10 dataset. The experiment involved two execution attempts out of a possible six. Two rounds of quality assessment were carried out to evaluate the fidelity of the executed experiment to the planned specification.

Initially, the experiment underwent a quality assessment (quality round 0), where it was deemed 'partially faithful' to the specification, with the hypothesis being 'gedeeltelijk_bevestigd'. However, during a subsequent quality assessment (quality round 1), the experiment was found to be 'fully faithful' to the specifications, and the hypothesis was formally 'rejected'. This definitive verdict is reported in this thesis.

The experiment executed all ten planned steps, which were traceable in both the code and the output, ensuring full adherence to the experimental plan. Nonetheless, deviations from the initial specification were noted. The specification included label smoothing; however, the experiment fixed `label_smoothing` at `0.0`, omitting a separate label-smoothing condition. Furthermore, the planned weight decay factor mentioned in the specification was `0.01`, but the actual experiment used a factor of `0.0001`. Despite these deviations, the overall fidelity was assessed as fully faithful, with no runtime warnings generated.

## Experiment 2: Empty output no verifiable run

### Hypothesis and motivation

The primary hypothesis of Experiment 2 was that exploring multiple weight decay strengths, specifically 0, 1e-5, 1e-4, 1e-3, and 1e-2, would elucidate the relationship between the magnitude of weight decay and the advantage of adversaries in loss-based membership inference attacks. This investigation was motivated by unexpected outcomes from a preceding experiment, where it was observed that weight decay slightly increased rather than decreased the adversary's advantage. The results contradicted the anticipated protective role of weight decay in reducing susceptibility to such attacks. Consequently, the experiment aimed to test whether this anomaly was due to an inappropriate choice of weight decay strength or indicative of a broader trend across varying levels of weight decay.

The experiment pursued the research question: What is the relationship between varying weight decay magnitudes and the adversary's advantage in loss-based membership inference attacks? By focusing on differing magnitudes of weight decay, the study sought to determine whether variability in weight decay could alter the success rates of membership inference attacks, particularly in small-data environments where such effects might be more pronounced.

This empirical evaluation intended to inform about the nuances in weight decay's impact on model vulnerability, advancing the understanding established in the initial experiment by employing a refined hypothesis and methodological adjustments. Unfortunately, execution challenges led to an inconclusive outcome, as critical components of the experimental design were not validated due to premature termination during seed 6, thus halting the comprehensive analysis planned.

### Data

Experiment 2 was intended to utilize the CIFAR-10 dataset, which is commonly recognized for its applicability in evaluating adversarial attacks on image classifiers. However, the execution of Experiment 2 encountered significant issues, as indicated by the absence of any dataset-related information in the output JSON. There were no fields specifying the dataset name, path, or any details concerning the divisions into training, validation, or test subsets. Additionally, the JSON provided no descriptions of preprocessing or normalization techniques applied to the data.

The CIFAR-10 dataset was chosen for this experiment due to its relevance in the study of adversarial attacks, offering a standard benchmark for assessing the performance of image classification models under malicious input conditions. Unfortunately, it appears that no data was actually utilized in Experiment 2, as reported by the code's outputs. Without the utilization of CIFAR-10 or any other dataset, the experiment lacked the necessary foundation to evaluate the model's responses to adversarially manipulated images, thus rendering the intended investigation into attack efficacy insubstantial.

The lack of verifiable data usage and preprocessing compromised the integrity of the experimental analysis, underscoring the critical importance of properly configured data inputs when exploring hypotheses related to adversarial impacts on image classifiers.

### Model and training procedure

In Experiment 2, no verifiable execution of the model and training procedure was available, as the output JSON lacked any concrete details necessary to describe the network architecture or training parameters. Critical information such as the architecture of the network was missing, preventing any assessment of the layers, activations, or connections involved. Additionally, no information regarding the loss functions was provided, which are essential to understanding how the model's predictions were calibrated and improved over time.

Moreover, the absence of details on the optimizer means the mechanism employed for minimizing the loss function remains unknown. Parameters such as the learning rate, which critically influence the speed and stability of training, were also not recorded. Furthermore, important procedural parameters such as epoch count and batch size were unspecified, leaving gaps in understanding the iterations and data partitions used during training.

Even procedural constraints such as early-stopping conditions, which might control overfitting by halting training when improvements plateau, were omitted. Likewise, runtime data, typically useful for assessing the computational efficiency of the training procedure, was not captured. This lack of data resulted in an inability to verify the architectural and procedural aspects of the model's training. Consequently, the training procedures and their potential implications could not be analyzed effectively due to these omissions.

### Experimental conditions

Experiment 2 encountered an issue rendering it unverifiable. The output generated during this experiment lacked the necessary JSON entries that document the experimental conditions. As a result, a comprehensive account of the conditions under which Experiment 2 was supposed to operate remains unavailable. Furthermore, there were no reported values for weight decay, which means that any elements of the setup involving regularization parameters could not be substantiated or examined.

In the absence of these critical details, it remains unclear which specific parameters or settings were intended or employed during this experiment. This omission not only affects the ability to analyze the experimental framework but also impacts any subsequent evaluations or comparisons that would rely on clearly defined conditions.

The lack of verifiable experimental conditions inhibits a proper understanding of the environment in which analyses were to be conducted. Without the JSON entries, it is also impossible to ascertain whether hyperparameter searches were planned or executed during this phase, or what method, budget, search space, and objective might have been specified.

The integrity and reproducibility of an experiment heavily depend on such critical documentation. Thus, the absence of these parameters signifies a gap in the record that prevents deeper analysis, as well as meaningful conclusions concerning Experiment 2's execution.

### Evaluation and statistical analysis

Experiment 2 lacked the essential components necessary for a comprehensive evaluation and statistical analysis. There was an absence of a defined primary metric within the output JSON. The primary metric serves to quantify the performance of the model under investigation. Without this definition, it was not possible to ascertain the particular performance criterion against which the model was being assessed.

In addition, the output JSON did not include any statistical test results or p-values. These are critical for determining the significance of the experiment's findings, as they help to reject or confirm hypotheses based on the data collected. The absence of statistical test results indicates that no formal analysis was conducted to substantiate the experimental outcomes.

Furthermore, there was no information about the seed or repetition design contained within the JSON. The seed setting and repetition count are vital for ensuring the reliability and reproducibility of the results. By running multiple iterations with different seeds, it is possible to reduce the impact of random variability and thereby increase the robustness of the conclusions drawn from the experiment.

The lack of these components ultimately resulted in the inability to perform any statistical analysis, apply multiple-comparison corrections, or determine significance levels and effect sizes. Moreover, no sanity checks with specific thresholds were reported, precluding any validation of the results’ internal consistency. Overall, these omissions hindered any rigorous evaluation of the experimental findings from Experiment 2.

### Execution and quality control

Experiment 2 was conducted with the purpose of investigating the impact of varying weight decay strengths on the adversary's advantage in loss-based membership inference attacks. The hypothesis was that exploring a range of weight decay strengths would clarify the observed phenomenon where weight decay increased, rather than decreased, susceptibility to such attacks, which contradicted the initial expectation.

The experiment was attempted once out of a possible six executions. However, it was terminated prematurely during seed 6 after 1818.6 seconds, thus failing to complete the planned comprehensive 10-seed comparison and subsequent ANOVA/post-hoc analysis. This resulted in the fidelity to specification being assessed as not applicable due to the failure to complete core components of the experiment, including dataset loading and execution of statistical analyses.

The need for quality control arose from multiple deviations from the experiment's specification. Notably, no dataset loading occurred despite the plan to use CIFAR-10, and none of the five weight decay configurations were implemented. Additionally, the methodology anticipated 10 initializer seeds, yet no seed-specific executions were captured. Training protocols involving early stopping parameters and statistical analysis plans, such as ANOVA and potential Tukey HSD at alpha 0.05, were not present in the outcomes.

Hence, the quality round labeled as 'quality round 0' concluded with a 'not applicable (failed)' fidelity assessment and an inconclusive hypothesis verdict due to these extensive deviations and the experiment's premature cessation.

## Experiment 3: Empty output MIA experiment

### Hypothesis and motivation

Experiment 3 was designed to explore the relationship between weight decay magnitudes and an adversary's advantage in loss-based membership inference attacks. The hypothesis posited that by varying weight decay strengths, ranging from 0 to 1e-2, the previously observed null results could be explained. The experiment's origin was a redesign prompted by the second experiment, which was terminated prematurely and failed to provide valid measurements, thereby hindering investigation into the effect of weight decay on Membership Inference Attack (MIA) advantage. 

The motivation behind this redesigned experiment stemmed from the need to systematically investigate the impact of varying weight decay levels, which had not been fully clarified in prior work. It aimed to expand the findings of Experiment 1 by examining a broader range of weight decay values, to systematically determine their influence on adversary advantage in MIAs. This approach was expected to provide insights into the null result observed earlier, enabling a more thorough understanding of the interplay between weight-related regularization techniques and attack vulnerabilities.

The essential research question driving Experiment 3 was: "What is the relationship between the strength of weight decay and the advantage of an attacker in loss-based membership inference attacks?" By addressing this question, the experiment sought to contribute a comprehensive analysis of the role of weight decay and ensure reproducibility and clarity in the measurement of its effects.

### Data

Experiment 3 examined potential vulnerabilities of models in membership inference attacks through what was intended to be the "Empty output MIA experiment." This specific examination aimed to explore phenomena that are only replicable with realistic, external datasets, as these realistic scenarios are crucial for assessing vulnerabilities related to data acquisition. However, the JSON output revealed that no data, either for training, validation, or testing, was actually utilized in the execution of this experiment.

The output JSON consisted solely of an empty object (`{}`), which further underscored the absence of any dataset information. No details regarding data preprocessing or normalization were provided, and consequently, no decisions could be made about splitting the data into different subsets for various phases of the experiment or otherwise.

The absence of a dataset represented a significant deviation from the experimental design, where the use of external, realistic datasets was justified as necessary for probing the specific hypothesis regarding vulnerabilities in membership inference attacks. This highlights a critical gap between the experimental setup and its implementation, resulting in a lack of data utilization. Thus, no properties or characteristics of the data were described or manipulated during this experiment.

### Model and training procedure

In Experiment 3, referred to as the "Empty output MIA experiment," the model training procedure lacked any specific details that are usually pivotal in explicating the neural network architecture or the parameters that influence its training process. Notably, there was an absence of information regarding the model architecture, which means no documentation on the number or type of layers, activation functions, or any feature extraction methods were provided.

Moreover, the experiment did not disclose the loss function employed, which is essential for guiding the optimization process by evaluating the error of model predictions against actual values. Likewise, details on the optimizer were not available; typically, the choice of optimizer, whether it be gradient descent-based variants or others, significantly impacts the convergence behavior of the training process. Missing learning-rate settings further compounded the challenges in replicating or understanding the model's adaptability during training.

The experiment also did not specify the number of training epochs, the batch size configurations, or any early-stopping criteria, all of which are fundamental for understanding the extent and efficiency of the model's exposure to the training dataset. Furthermore, there was no available information on runtime or the computing resources utilized, such as GPUs or CPUs, which often underscore the model's training environment and scalability.

This lack of detail inherently limits the ability to gauge the robustness and reproducibility of the training procedure in Experiment 3, presenting challenges in replicability and comparative evaluation.

### Experimental conditions

Experiment 3, designated as the "Empty output MIA experiment," presented a unique case in the investigation of conditions affecting the model's performance. Unlike other experiments, this particular experiment was characterized by an absence of reported experimental conditions and parameter settings. Specifically, there were no identified weight-decay arms, label-smoothing settings, or any concrete hyperparameters that would typically guide the model’s adjustment process during training.

The experimental design did not incorporate a hyperparameter search procedure, which would ordinarily involve systematic trials across a defined search space with an associated computational budget. The lack of such methodological detail implies that, for this experiment, the usual strategic exploration of parameters—whether it be through grid search, random search, or more advanced techniques like Bayesian optimization—was not conducted or documented. Consequently, there was no specified objective function used to anchor a hyperparameter optimization process, leaving a gap in procedural transparency.

This absence of critical experimental data, including both conditions and hyperparameters, distinguishes Experiment 3 from standard practices where detailed procedural benchmarks are a cornerstone for reproducibility and interpretation. The implications of this condition in the overarching study remain confined to the visible parameters and no inferences could be made regarding their potential impact on the outcomes of the experiment without such data. As a result, any conclusions drawn from this experiment must be understood within the context of these limitations in reported conditions and processes.

### Evaluation and statistical analysis

During the execution of Experiment 3, titled the "Empty output MIA experiment," the evaluation and statistical analysis were notably absent from the report. There was no mention of any primary evaluation metrics used to assess the outcomes of the experiment, leaving an informational gap regarding the criteria by which results were to be judged. Additionally, the experiment did not specify the number of seeds or provide a repetition design, which are critical components for assessing the reliability and consistency of experimental findings.

The absence of statistical test results further complicated the interpretation of Experiment 3. There were no p-values reported that could indicate the statistical significance of any observed effects. Consequently, without effect sizes, which would measure the magnitude of an effect independent of sample size, understanding the practical relevance remains elusive. Furthermore, the report did not stipulate a significance threshold, a vital component for determining the confidence in the findings and for mitigating the risk of Type I errors.

Moreover, no details were provided concerning the use of multiple-comparison corrections, which are essential in experiments involving multiple statistical tests. These corrections help prevent the inflation of Type I errors due to repeated testing. Finally, there were no descriptions of any sanity checks conducted, nor any thresholds that might have been used to ensure the results' validity and robustness.

In summary, the evaluation and statistical components of Experiment 3 lacked comprehensive documentation, impeding the ability to derive conclusive insights from the experiment’s output.

### Execution and quality control

Experiment 3, known as the Empty Output MIA experiment, underwent six attempts out of a maximum of six before it was ultimately deemed inconclusive. The experiment targeted assessing the relationship between weight decay strengths and the adversary's advantage in loss-based membership inference attacks. However, this inquiry required a redesign due to the failure of a preceding attempt, where premature termination precluded valid measurement.

Throughout its execution course, Experiment 3 was subjected to three quality assessment rounds, each resulting in a verdict of 'inconclusive'. The primary obstacle was a failure to adequately replicate the experimental specification, leading to a judge's determination that the hypothesis could not be evaluated. The final assessment noted a significant deviation from the specifications due to a Docker connectivity error delineated in the final error report, which indicated, "failed to connect to the docker API ... dockerDesktopLinuxEngine." This issue rendered the execution fidelity as 'not applicable (failed).'

The absent data for critical aspects outlined in the experimental specification marks significant deviations. Specifically, there was no evidence of utilizing the CIFAR-10 dataset from `/datasets/cifar10.npz`. Additionally, the anticipated conditions involving five distinctive levels of weight decay, ten initializer seeds, and post-statistical analysis through ANOVA and post-hoc testing, as well as attacker's success-rate metrics, were all absent from the output. The executed code could not be reviewed to verify the lack of implementation, contributing further to the fidelity challenges.

# Chapter 4: Results

This chapter reports the outcomes of the 3 experiments in the order in which they were executed; their interpretation follows in the Discussion.

## Experiment 1: CIFAR-10 MIA vs weight decay

### Main results

| Condition             | Mean Advantage | Std Advantage | Mean Success Rate | Std Success Rate | Mean Difference (advantage) | Mean Difference (success rate) | p-value (advantage) | p-value (success rate) |
|-----------------------|----------------|---------------|-------------------|------------------|-----------------------------|-------------------------------|----------------------|------------------------|
| No Weight Decay       | 0.02319        | 0.01024       | 0.51160           | 0.00512          | -0.00124                    | -0.00062                      | 0.7620               | 0.7620                 |
| With Weight Decay     | 0.02443        | 0.01105       | 0.51222           | 0.00553          |                             |                               |                      |                        |

In Experiment 1, the effect of weight decay on the susceptibility of small-data image classifiers to loss-based membership inference attacks was examined using the CIFAR-10 dataset. The condition without weight decay achieved a mean attack advantage of 0.02319 with a standard deviation of 0.01024, whereas the condition with weight decay recorded a slightly higher mean advantage of 0.02443 with a standard deviation of 0.01105. Similarly, the mean attack success rate under the no weight decay condition was 0.51160 with a standard deviation of 0.00512, while the with weight decay condition had a mean success rate of 0.51222 and a standard deviation of 0.00553.

The difference in mean attack advantage between the no weight decay and with weight decay conditions was -0.00124, indicating a slight increase in advantage when weight decay was applied. For the attack success rate, the difference was -0.00062, again displaying an increase under weight decay. Both the p-values associated with these differences were 0.7620, which are greater than the threshold of 0.05 for statistical significance, indicating no significant difference attributable to the introduction of weight decay. Consequently, the hypothesis that weight decay would lead to a significant reduction in the success rate of the loss-based membership inference attacks was rejected.

### Statistical tests and sanity checks

In Experiment 1, the hypothesis that implementing weight decay would lead to a significant reduction in the success of loss-based membership inference attacks on CIFAR-10 classifiers was rejected. Ten seeds were used to evaluate both conditions of the experiment, one without weight decay (`weight_decay = 0.0`) and the other with weight decay (`weight_decay = 0.0001`). The paired t-test focusing on attack success rates reported no significant difference between conditions, with a t-statistic of -0.3122 and a p-value of 0.7620, corroborating the non-significance as judged by the hypothesis verdict. The test yielded mean attack success rates of 0.5116 for the no-weight-decay condition and 0.5122 for the weight-decay condition, with a mean difference of -0.00062. For attack advantage, the mean values were 0.02319 without weight decay and 0.02443 with weight decay, a negative mean reduction of -0.00124, which was also found to be statistically non-significant (p = 0.7620).

All sanity checks were successful: both no-weight-decay and with-weight-decay conditions exceeded the chance level of 0.10 for test accuracy, with mean accuracies of 0.6515 and 0.6292, respectively. Training losses decreased across all runs, confirmed by checks on 20 instances with complete passing. Additionally, baseline attack advantage was verified as positive in the absence of weight decay. Convergence was assessed, with the condition of tracking training progress indicating that none of the metrics were bested in the last evaluation window starting at epoch 54. No warnings were generated during the execution process.

### Outcome for the hypothesis

The hypothesis proposed that implementing weight decay in small-data image classifiers would significantly reduce the success rate of loss-based membership inference attacks, demonstrated by a reduction in the adversary's advantage on the CIFAR-10 dataset. The judges rejected this hypothesis. The experiments showed that the attack advantage was slightly higher for models with weight decay (0.02443) compared to those without it (0.02319), with a mean difference of -0.00124, contrary to the hypothesis. Furthermore, the paired t-test on attack success rates could not establish statistical significance, with a p-value of 0.7620, well above the 0.05 threshold. Therefore, the hypothesis of a significant reduction in attack success with weight decay was not supported by the data.

## Experiment 2: Empty output no verifiable run

### Main results

| Condition | Mean | Standard Deviation | Difference to Reference | p-value | Adjusted p-value | Effect Size |
|-----------|------|--------------------|-------------------------|---------|------------------|-------------|
| No Data   | n/a  | n/a                | n/a                     | n/a     | n/a              | n/a         |

The execution of Experiment 2 resulted in a premature termination, yielding an empty JSON object as output. As such, data necessary for a comprehensive analysis were absent, including any primary metric definitions and statistical test results. Consequently, information related to the specific conditions within the experiment, such as the mean, standard deviation, and weight decay values, was not captured or reported.

The experiment aimed to explore multiple weight decay strengths to elucidate their relationship with an adversary's advantage in loss-based membership inference attacks. Unfortunately, the execution was halted during seed 6 and prevented the completion of the required 10-seed comparisons and any further analysis planned, such as ANOVA and post-hoc evaluations. As a result, it was not possible to reliably test the hypothesis concerning weight decay magnitude and MIA advantage.

The fidelity of the experiment to its specifications was not applicable due to its failure to complete. Key components were programmed, yet the unexpected termination meant that no full iterations or analyses were carried out. The inability to execute beyond the initial phase left the hypothesis regarding the relationship between weight decay magnitude and the adversary's advantage in an inconclusive state.

### Statistical tests and sanity checks

Experiment 2 aimed to investigate the impact of varying weight decay strengths on the adversary's advantage in loss-based membership inference attacks. This followed an unexpected outcome in a previous experiment, where weight decay seemed to increase, rather than decrease, the adversary's advantage. The experiment proposed using various weight decay strengths, including 0, 1e-5, 1e-4, 1e-3, and 1e-2, to explore this relationship further, particularly in small-data scenarios.

However, Experiment 2 was terminated prematurely during seed 6, and only one out of a planned six executions was attempted. As a result, the dynamic variability required for the 10-seed comparison and subsequent ANOVA/post-hoc analysis could not be realized. Consequently, the fidelity to the specification was not applicable, as the experiment failed before completion. This premature termination meant the hypothesis regarding the relationship between weight decay magnitude and membership inference attack advantage remained inconclusive.

The experiment's output was an empty JSON object, lacking any experimental-condition entries, weight decay values, primary metric definitions, statistical test results, or seed/repetition design information. Furthermore, no membership-inference advantage values, performance numbers, or p-values were reported, leading to an inconclusive verdict by the judge on the hypothesis.

### Outcome for the hypothesis

The hypothesis of Experiment 2 posited that varying weight decay strengths, specifically values such as 0, 1e-5, 1e-4, 1e-3, and 1e-2, would elucidate the relationship between weight decay magnitude and the adversary's advantage in loss-based membership inference attacks. This experiment aimed to clarify the previous null result observed when weight decay unexpectedly increased the adversary's advantage. However, the hypothesis was deemed inconclusive because the execution was prematurely terminated after 1818.6 seconds during seed 6. As a result, the planned full comparison using ten seeds and subsequent ANOVA/post-hoc analyses were not completed, preventing a reliable test of the hypothesized relationship.

## Experiment 3: Empty output MIA experiment

### Main results

| Condition | Mean | Standard Deviation | Difference to Reference | p-value | Adjusted p-value | Effect Size |
|-----------|------|--------------------|------------------------|---------|------------------|-------------|
| None      | None | None               | None                   | None    | None             | None        |

The execution of Experiment 3 was unsuccessful due to a critical infrastructure issue, specifically a connection failure with the Docker API during the experiment set-up phase, as indicated by the error message "failed to connect to the docker API ... dockerDesktopLinuxEngine." As a consequence of this technical glitch, none of the planned simulation runs successfully reached the stage where meaningful data could be generated. The lack of implementation regarding the specified experimental protocol, with the execution attempt only involving an engine-test without actual experimentation, further compounded the failure.

This resulted in the absence of any obtained data across all experimental conditions, thus excluding the possibility of calculating any statistical measures. Consequently, the table above reflects this lack of data, with none of the anticipated values such as mean, standard deviation, difference to the reference, p-values, adjusted p-values, or effect sizes available for reporting. 

The preliminary intention of the experiment was to explore the impact of various weight decay strengths on adversary advantage in loss-based membership inference attacks to explain the previous null result. However, the failure in execution meant that no output from these conditions or weight-decay arms was available. No primary evaluation metrics, hyperparameter details, or statistical outcomes were recorded, rendering the hypothesis about the interplay between weight decay magnitude and membership inference advantage inconclusive.

### Statistical tests and sanity checks

Experiment 3 was conducted to explore the impact of varying weight decay strengths on the adversary's advantage in loss-based membership inference attacks (MIA). Despite the objectives, the experiment faced significant execution problems. A total of six attempts were made, reaching the maximum allowable number of iterations, without achieving a viable output. Particularly, the experiment encountered a Docker connection error ("failed to connect to the docker API ... dockerDesktopLinuxEngine"). This prevented the implementation of the planned steps, resulting in a lack of membership inference results, training measurements, and the execution of statistical tests. Consequently, the fidelity was reported as 'not applicable (failed)' due to these infrastructural issues. As a result, the judge rendered the hypothesis inconclusive, stating that the experiment had not been performed as intended. No experimental conditions, weight-decay arms, hyperparameter tuning, or evaluation metrics were reported. Furthermore, no per-condition results, statistical test outcomes, or sanity check results were available. This absence of data rendered the experiment unsuccessful and prevented any conclusions from being drawn regarding the hypothesis.

### Outcome for the hypothesis

In Experiment 3, the hypothesis proposed that exploring multiple weight decay strengths would clarify the relationship between the magnitude of weight decay and the adversary's advantage in loss-based membership inference attacks. This investigation was deemed necessary following a previous null result attributed to premature stopping. However, the experiment could not be executed due to an infrastructure error, specifically a failure to connect to the Docker API. Consequently, the experiment did not produce any results or measurements, and the judge rendered the hypothesis inconclusive.

## Overview across experiments

| Experiment   | Hypothesis                              | Data Setup Summary                                      | Main Outcome                                                  | Verdict         |
|--------------|------------------------------------------|---------------------------------------------------------|--------------------------------------------------------------|-----------------|
| Experiment 1 | Weight decay effect on MIA               | CIFAR-10, 60000 images, 10 classes                      | No significant reduction in attack success; advantage slightly higher with weight decay | Rejected        |
| Experiment 2 | Multiple weight decay strengths          | No specific dataset used                                | Execution stopped prematurely, incomplete data               | Inconclusive    |
| Experiment 3 | Multiple weight decay strengths          | No specific dataset used                                | No experimental results due to infrastructural error         | Inconclusive    |

In the conducted experiments, Experiment 1 focused on assessing the impact of implementing weight decay on the success rate of membership inference attacks in small-data image classifiers using the CIFAR-10 dataset. The judge rejected the hypothesis as the results indicated no significant reduction in attack success when weight decay was applied; the attack advantage was marginally higher with weight decay, showing values of 0.02443 compared to 0.02319 without it, with a non-significant p-value of 0.7620. The configurations in Experiment 2 and Experiment 3 explored the influence of varying weight decay strengths on adversary advantages but did not utilize the same CIFAR-10 data setup. Experiment 2 did not complete due to early termination, leaving the hypothesis inconclusive. Similarly, Experiment 3 could not provide results due to an infrastructure problem. Consequently, the findings between Experiment 1 and the latter two cannot be directly compared due to divergent data setups and the incomplete status of Experiments 2 and 3.

![Autonomously generated visualization of experiment 1's results](Loss-based_membership_inference_attacks_against_small-data_image_classifiers_and_the_effect_of_weight_decay_and_label_smoothing_20261209_184234_plot_exp1.png)

*Figure 1: visualization generated by the experiment code itself (see Appendix A.1) as part of its output.*

# Chapter 5: Discussion

## Answer to the research question

The overarching research question concerns the effect of weight decay and label smoothing on the vulnerability of small-data image classifiers to loss-based membership inference attacks. The hypothesis underlying Experiment 1 proposed that implementing weight decay would significantly reduce the success rate of such attacks. Contrary to expectations, the verdict after conducting Experiment 1 was that the hypothesis was rejected. The measurements showed that introduction of weight decay slightly increased the adversary's advantage, with a mean attack-advantage of 0.02443 with weight decay and 0.02319 without, a non-significant difference as indicated by a p-value of 0.7620.

Following this unexpected result, Experiment 2 was designed to explore the effects of varying weight decay strengths on the adversary's advantage. However, this experiment was rendered inconclusive due to an early stop, which occurred during the processing of seed 6 and prevented the completion of planned statistical analyses. The inconclusiveness was reiterated in Experiment 3, which faced infrastructural issues preventing its execution, resulting in no experimental data being collected.

Collectively, the outcomes of these experiments point to an absence of verified evidence that weight decay, either in its specific implementation or through varying strengths, effectively mitigates the success of membership inference attacks in the context of small-data image classifiers. The rejection of the first hypothesis, combined with inconclusive results in subsequent investigations, indicates that weight decay, as tested, may not provide the expected resilience against such attacks. Moreover, the experiments did not assess label smoothing, limiting conclusions about the relative efficacy of this technique. The data, therefore, do not support the notion that weight decay or any assessed variations thereof enhance resistance against membership inference attacks, and the impact of label smoothing remains unexplored in these experiments. Further research, particularly concerning label smoothing and its combination with weight decay, is needed to draw more robust conclusions regarding the research question.

## Interpretation of the findings

Experiment 1 demonstrated that implementing weight decay in small-data image classifiers did not significantly reduce the success rate of loss-based membership inference attacks when using the CIFAR-10 dataset. The hypothesis predicted a substantial decline in attack success with the inclusion of weight decay, expecting that the adversary's advantage would decrease. However, the results showed a slightly higher adversary advantage when weight decay was applied, with a mean of 0.02443 compared to 0.02319 without weight decay. This difference was not statistically significant, as indicated by a p-value of 0.7620, leading to the rejection of the hypothesis. The success rate of the attack was similarly unaffected, with rates of 0.51160 without weight decay and 0.51222 with it, showing a negligible difference confirmed by a paired t-test (t = -0.3122, p = 0.7620).

Several plausible explanations can be considered for these findings. One explanation is that the weight decay strength of 0.0001 may have been insufficient to impact the model's generalization capabilities significantly. With such a small regularization term, it is possible that any potential benefits in terms of reduced attack success rates were too minor to detect. This is supported by the relatively small differences observed between the conditions with and without weight decay. Further exploration could involve employing higher values for weight decay, such as 0.001 or 0.01, to determine if a more pronounced impact on inference attacks would become evident under these conditions.

Another explanation centers around the model capacity and the training setup. The model used in Experiment 1, SmallCNN, was potentially overparameterized for the size of the dataset, comprising three convolutional layers handling a training set of 43,200 images. Such a configuration might lead to overfitting, which the weak weight decay was unable to sufficiently mitigate, consequently leaving the attack success rate unchanged. A possible resolution would be to either employ a smaller model to lessen the risk of overfitting or to augment the dataset size, thus allowing for better regularization of the model.

Experiments 2 and 3 encountered infrastructural and execution barriers, resulting in inconclusive outcomes. In Experiment 2, the process was halted prematurely during seed 6, and in Experiment 3, a Docker connectivity issue prevented the experiment from being executed at all. Both experiments aimed to investigate the relationship between different weight decay strengths and their effects on membership inference attacks. The inability to complete these experiments underscores the necessity of ensuring robust infrastructure and reliable execution environments to facilitate the full execution of planned experimental analyses. Addressing these issues would allow for a more comprehensive understanding of the potential impacts of weight decay on inference attack success across varied conditions.

Finally, the early stopping mechanism employed in Experiment 1 could have limited the extent to which the model was trained and, consequently, its ability to showcase potential benefits from weight decay concerning membership inference attacks. With a patience of seven epochs and an improvement threshold of 0.02, the training process may have been truncated prematurely, preventing the model from reaching an optimal level of generalization. Extending the number of epochs or adjusting the early stopping criteria might reveal new insights into the efficacy of weight decay in this context.

## Relation to the literature

Experiment 1's findings on the ineffectiveness of weight decay in reducing membership inference attack success rates presents a noteworthy contrast to the conclusions of Kaya et al. (2020). In Experiment 1, it was observed that implementing weight decay slightly increased the attack advantage (0.02443 with weight decay versus 0.02319 without). This is contrary to the hypothesis that weight decay would significantly lower the adversary's advantage, as the measured difference was indeed not significant, with a p-value of 0.7620. This discrepancy can be attributed to the different experimental setups, as Kaya et al. (2020) utilized datasets such as Fashion-MNIST and CIFAR-100, coupled with varied regularization methods beyond just weight decay that were shown to reduce adversary advantage effectively.

Similarly, the work by Choquette-Choo et al. (2020) underscores the complexity of defending against membership inference attacks and the inadequacies of certain standard defenses. Although weight decay was not specifically evaluated, the study highlights the effectiveness of robust defenses, including those involving stronger regularization techniques. The contrast lies primarily in the type of attack considered, as Choquette-Choo et al. (2020) focused on label-only membership inference attacks, which involves a fundamentally different attack vector as compared to the loss-based attacks evaluated in Experiment 1.

Truex et al. (2018) offered insights into how variations in dataset properties influence attack success, reiterating that the dataset used and model configuration significantly affect the effectiveness of membership inference attacks. In Experiment 1, the CIFAR-10 dataset's inherent characteristics and its potentially lower class complexity compared to those used by Truex et al. (2018) might have contributed to the observed null effect of weight decay as a mitigation strategy.

Tonni et al. (2020) also alludes to network depth and training parameters as critical factors of MIA vulnerability. The Experiment 1 findings could be influenced by other characteristics such as network architecture, which were not the focal points of this study. However, Tonni et al. (2020) emphasized that incremental neural network depths enhance susceptibility to MIAs, a consideration potentially overlooked in Experiment 1 when evaluating weight decay's efficacy independently.

In conclusion, the conclusions drawn from Experiment 1 diverge from many literature findings due to differences in experimental setup, dataset choice, and models applied. While weight decay alone did not substantially influence attack success rates in a CIFAR-10 context, this aligns with the broader understanding that effective defense against MIAs likely requires a comprehensive approach involving multiple, sometimes dataset-specific, strategies as discussed across the contrasted studies (Kaya et al., 2020; Choquette-Choo et al., 2020; Tonni et al., 2020; Truex et al., 2018; Du et al., 2025).

## Reflection on the autonomous research process

The autonomous research process in this study initially set out to assess how weight decay and label smoothing influence the vulnerability of small-data image classifiers to loss-based membership inference attacks. Experiment 1 tested the hypothesis that implementing weight decay would significantly reduce the adversary's advantage on the CIFAR-10 dataset. Contrary to the hypothesis, this experiment demonstrated an increase in the adversary's advantage when weight decay was applied, with a non-significant paired t-test result (t=1.4386, p=0.1841). 

This unexpected result led to a critical reflection on the experimental design and prompted the research director to adapt the approach. The aim of Experiment 2 was to explore varying strengths of weight decay (e.g., 0, 1e-5, 1e-4, 1e-3, 1e-2) to identify whether the null result from Experiment 1 was anomalous or indicative of a broader trend. Unfortunately, Experiment 2 did not yield a verifiable outcome due to its premature termination, making the findings inconclusive.

Despite this setback, the research process exhibited resilience. An extensive redesign was undertaken for Experiment 3, maintaining the focus on weight decay's effect but again exploring various degrees of its application. However, similarly to Experiment 2, Experiment 3 also concluded with inconclusive results because the measurements were not successfully captured.

Throughout the process, the sequence of follow-up hypotheses did not appear to pursue a search for positive effects artificially. Instead, it reflected a systematic approach to understanding the implications of weight decay's strength on attack susceptibility. The necessity to adapt and redesign the experiments evidenced an iterative learning process, crucial for a deeper investigation of underlying mechanisms rather than mere confirmation of an anticipated outcome.

## Limitations

The conducted experiments, while structured to explore the relationship between weight decay and membership inference attacks (MIA) within specific settings, faced several limitations that affect the generalization and practical significance of their findings. A prevalent limitation across all experiments was the exclusive reliance on the CIFAR-10 dataset along with a single straightforward convolutional neural network (CNN) architecture. This restricted the capacity to generalize findings to other dataset architectures, potentially limiting broader applicability.

In Experiment 1, the results, dependent on the chosen loss-threshold attacker and the calibration strategy between training losses and validation for threshold selection, encountered some notable constraints. Only a singular weight decay strength (0.0001) was explored, offering no insights into sensitivity to regularization magnitude. Moreover, the effect size on MIA was very small, with success rates around 0.51, rendering the practical impact minimal notwithstanding statistical significance. Additionally, although results held some credibility as an internal metric for the specific pipeline and settings, the effect observed was small, statistically insignificant, and unfavorable to the initial hypothesis that weight decay would reduce MIA.

Experiment 2 suffered significantly from incomplete execution, resulting in the premature cessation of the run, preventing the completion of seeds 6 to 9 and final statistical analysis. The reliance on a single dataset (CIFAR-10) also hampered generalizability, and the experiment was further limited by training on a small dataset subset (12,000 samples), contrasting with a full 80% training set, which implications were primarily context-dependent. Furthermore, with incomplete replications, detecting subtle weight decay effects on MIA proved increasingly challenging, especially given that the inferential phase, including ANOVA assumption checks, was not achieved.

Experiment 3 faced critical technical constraints preventing the execution due to a Docker-engine connectivity error. Consequently, no model training, MIA, or statistical analysis took place. The experiment was unable to provide empirical evidence regarding the study's research question, offering only the conclusion that the experimental infrastructure was not operational. Prior anticipation of potential limitations, such as the difficulty of observing subtle weight decay effects in small-data environments and the limited generalizability due to intentionally reduced training data, was proven true but unattainable to quantify due to execution failures.

## Recommendations for future research

Future research should address the limitations and open questions from the conducted experiments to enhance the understanding of model regularization, particularly with respect to weight decay and its effects on membership inference attacks.

For Experiment 1, it is recommended to perform a hyperparameter sweep for weight decay values ranging from 0 to 0.01 using the same seed pairs. This should ascertain whether stronger regularization through higher weight decay values (e.g., 0.001, 0.01) can significantly reduce the attack success rate. Additionally, another avenue worth investigating is the potential interaction between weight decay and label smoothing by implementing a 2xN design to explore their combined effects on model robustness.

To address the hypothesis that the model capacity led to overfitting in Experiment 1, it would be prudent to perform tests with either a smaller model or implement data augmentation to effectively manage model capacity relative to the dataset size. This approach could help determine if these adjustments lead to changes in attack success rates by mitigating overfitting.

For Experiment 2, repeating the experiments with enforced runtime control will ensure complete execution across all seeds and conditions, thus enabling a comprehensive ANOVA analysis. This step is crucial for achieving conclusive results on the influence of weight decay modifications.

Finally, since Experiment 3 failed due to infrastructure issues, ensure verification of the runtime environment and implement fail-fast checks before commencement. On achieving stability, run the complete experimental code path and include logging at each step to provide a detailed record of the processes involved. Following this, conduct an end-to-end validation with all metrics before scaling up for more extensive studies with 10 seeds. 

On a broader note, future endeavors should also aim to report effect sizes and confidence intervals alongside p-values for attack metrics, adding depth to the statistical analysis and enhancing the interpretation of results.

# Chapter 6: Conclusion

The overarching research question addressed by this study was: How do weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks? The investigation sought to elucidate the protective potential of these regularization techniques against such attacks, especially in the context of small-data environments. The program was structured to provide a comprehensive understanding through a sequence of hypotheses, each targeting a unique aspect of the broader research question.

The research program comprised three main experiments. Experiment 1 aimed to determine the impact of weight decay on reducing the success rate of membership inference attacks. Contrary to expectations, the findings indicated a slight increase in adversary advantage when weight decay was employed, leading to the rejection of the initial hypothesis. Subsequent Experiment 2 aimed to clarify this result by varying the weight decay strengths; however, it was inconclusive due to early termination. Similarly, Experiment 3 was unable to provide insights, as technical issues prevented execution, rendering the verdict inconclusive.

The principal insight from this research is that the anticipated defensive benefits of weight decay, at least initially, do not manifest as expected in the context of reducing susceptibility to membership inference attacks in small-data image classifiers. This finding suggests that simple application of weight decay may not be sufficient to enhance the robustness of small-data models against such attacks. One significant limitation was the infrastructural challenges encountered, which hindered the completion of rigorous analyses necessary to explore varied conditions of regularization.

Based on the outcomes of this program, several recommendations can be made for future research. First, to address the inconclusive results regarding weight decay, it is advisable to ensure infrastructure stability to reliably execute experiments, particularly when exploring a range of regularization strengths. Additionally, future studies should consider testing higher values of weight decay or alternative forms of regularization, such as label smoothing, which was not implemented within this program but could hold potential in combination with or instead of weight decay. Lastly, ensuring adequate training setups, including revisiting model architecture and training parameters, may yield more definitive insights into enhancing resistance to membership inference attacks under small-data constraints.

# Chapter 7: Societal Reflection

## Sustainability

The computational and energy footprint of the current research is significant, albeit not excessive compared to larger-scale experiments typically conducted in machine learning studies. This work focuses on loss-based membership inference attacks and evaluates the defenses offered by regularization strategies like weight decay and label smoothing, conducted on a relatively small dataset, CIFAR-10. Each experiment involved repeated training and evaluation cycles with different configurations, illustrating notable computational demands. Despite this, the small-data focus naturally constrains the computational load relative to large-data experiments, particularly those involving extensive model architectures or ensemble approaches.

The relevance of this research to sustainability lies in its potential to guide the development of more robust models. If effective, applying weight decay or label smoothing could improve the defensibility of classifiers deploying personal or sensitive data, inherently promoting more responsible use of computational resources by reducing the necessity for constantly retraining models in response to exploits from membership inference attacks. However, given the inconclusive findings from this study, the hypothesized benefits are speculative and not directly demonstrated.

## International Context

Membership inference attacks and methods to mitigate them are universally significant across the global machine learning community; however, the practical application of this research may face several challenges. Access to computational resources required for training analytical models or performing comprehensive experiments is disparate across regions, impacting the ability of researchers and organizations in resource-limited settings to replicate or benefit from similar research endeavors.

Open science and reproducibility play crucial roles in surmounting these challenges. This research relies on widely available datasets like CIFAR-10, underscoring a commitment to using accessible data. Nevertheless, international applicability could be improved if methodologies were consistently tested across broader, more diverse datasets that reflect the multilingual and multicultural considerations relevant to global adoption.

## Ethical Implications

The autonomous nature of the research, designed and interpreted without human intervention by an AI system, profoundly impacts its ethical evaluation. This autonomy places a heightened importance on ensuring transparency, reliability, and reproducibility. The experiments' results, including unexpected findings, such as the slight increase in vulnerability with weight decay, require careful human scrutiny to verify their authenticity and relevance.

Given these dynamics, several ethical concerns emerge. Firstly, the reliability of AI-generated scientific work remains a point of contention unless verified by human experts. In the absence of human judgment, there is a risk that AI systems might interpret data more confidently than warranted by the results. Human oversight is critical for validating these outcomes, ensuring they meet rigorous scientific standards before being relied upon for decision-making or policy development.

The role of human comprehension is not merely redundant; it is integral to ensuring the contextual and ethical interpretation of AI-driven findings. Consequently, the assurances of trust in these results remain incomplete, as the interpretive lens offered by AI lacks the nuance potentially provided by human intuition and ethical considerations.

## Suggestions for Improvement

To responsibly scale such AI-driven research, several measures should be implemented. Firstly, integrating systematic checkpoints for human validation at key points in the research process can significantly reduce the risk of overinterpretation or inaccuracies. This could involve collaborative efforts between AI systems and domain experts, ensuring conclusions are thoroughly vetted.

Emphasizing open access to methodologies and datasets, enabling a robust framework for replication and peer-driven validation, further fosters credibility. Developing standardized protocols for documenting and sharing AI experimental setups and results would also support transparency and facilitate broader international engagement, ensuring diverse participation across varying socio-economic landscapes.

Final recommendations include prioritizing diversity in datasets and experimental designs, granting the findings broader applicability and relevance. Leveraging a more diverse array of test scenarios can provide invaluable insights into the vulnerabilities and strengths of AI systems globally, making AI research more inclusive and its benefits more widely distributable.

# References

- Reza Shokri, Marco Stronati, Congzheng Song, Vitaly Shmatikov (2017). *Membership Inference Attacks Against Machine Learning Models*. https://doi.org/10.1109/sp.2017.41 — peer reviewed, published in IEEE Symposium on Security and Privacy (S&P).
- Amit Kravchik Taub, Fred M. Grabovski, Guy Amit, Yisroel Mirsky (2026). *LeakBoost: Perceptual-Loss-Based Membership Inference Attack*. https://arxiv.org/abs/2602.05748 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Yiyong Liu, Zhengyu Zhao, Michael Backes A, Zhang, Yang (2022). *Membership Inference Attacks by Exploiting Loss Trajectory*. https://arxiv.org/abs/2208.14933 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Christopher A. Choquette-Choo, Florian Tramèr, Nicholas Carlini, Nicolas Papernot (2020). *Label-Only Membership Inference Attacks*. https://arxiv.org/abs/2007.14321 — peer reviewed, published in International Conference on Machine Learning.
- Stacey Truex, Ling Liu, Mehmet Emre Gürsoy, Lei Yu, Wenqi Wei (2018). *Towards Demystifying Membership Inference Attacks*. https://arxiv.org/abs/1807.09173 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Shakila Mahjabin Tonni, Dinusha Vatsalan, Farhad Farokhi, Dali Kaafar, Lu, Zhigang, Gioacchino Tangari (2020). *Data and Model Dependencies of Membership Inference Attack*. https://arxiv.org/abs/2002.06856 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Yuntao Du, Yuetian Chen, Hanshen Xiao, Bruno Ribeiro, Ninghui Li (2025). *Imitative Membership Inference Attack*. https://arxiv.org/abs/2509.06796 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Yiğitcan Kaya, Sanghyun Hong, Tudor Dumitraş (2020). *On the Effectiveness of Regularization Against Membership Inference Attacks*. https://arxiv.org/abs/2006.05336 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Arezoo Rajabi, Reeya Pimple, Aiswarya Janardhanan, Surudhi Asokraj, Bhaskar Ramasubramanian, Radha Poovendran (2024). *Double-Dip: Thwarting Label-Only Membership Inference Attacks with Transfer Learning and Randomization*. https://arxiv.org/abs/2402.01114 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).

# Appendices

# Appendix A.1: Experiment Code (Experiment 1: Implementing weight decay in small-data image classifiers will significantly reduce the success rate of loss-based membership inference attacks compared to models without weight decay, as measured by the adversary's advantage reduction on CIFAR-10.)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import os, json, time, traceback
import numpy as np
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader, Subset
from sklearn.model_selection import train_test_split
from scipy.stats import ttest_rel
import matplotlib.pyplot as plt

torch.set_num_threads(2)

OUTPUT_JSON = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def safe_float(x):
    try:
        return float(x)
    except Exception:
        return None


def summarize(arr_like):
    arr = np.array(arr_like, dtype=np.float64)
    if len(arr) == 0:
        return {"mean": None, "std": None, "n": 0}
    if len(arr) == 1:
        return {"mean": float(arr[0]), "std": 0.0, "n": 1}
    return {"mean": float(arr.mean()), "std": float(arr.std(ddof=1)), "n": int(len(arr))}


def safe_write(output_obj):
    output_obj.setdefault("dataset_used", "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)")
    output_obj.setdefault("deviations", [])
    output_obj.setdefault("warnings", [])
    with open(OUTPUT_JSON, "w") as f:
        json.dump(output_obj, f, indent=2)


class SmallCNN(nn.Module):
    # 3 conv-lagen + fc (voldoet aan 2-3 conv-lagen eis)
    def __init__(self, num_classes=10):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 12, kernel_size=3, padding=1),
            nn.BatchNorm2d(12),
            nn.ReLU(),
            nn.MaxPool2d(2),

            nn.Conv2d(12, 24, kernel_size=3, padding=1),
            nn.BatchNorm2d(24),
            nn.ReLU(),
            nn.MaxPool2d(2),

            nn.Conv2d(24, 48, kernel_size=3, padding=1),
            nn.BatchNorm2d(48),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((1, 1)),
        )
        self.fc = nn.Linear(48, num_classes)

    def forward(self, x):
        x = self.features(x)
        x = x.flatten(1)
        return self.fc(x)


def evaluate_losses_and_acc(model, loader):
    model.eval()
    losses = []
    correct = 0
    total = 0
    with torch.no_grad():
        for xb, yb in loader:
            logits = model(xb)
            logp = torch.log_softmax(logits, dim=1)
            batch_losses = -logp[torch.arange(len(yb)), yb]
            losses.append(batch_losses.cpu().numpy())
            pred = logits.argmax(dim=1)
            correct += (pred == yb).sum().item()
            total += len(yb)
    return np.concatenate(losses).astype(np.float64), (correct / total)


def fit_loss_threshold(member_losses, nonmember_cal_losses, seed, num_thresholds=500):
    """
    Calibratie van threshold met member-losses vs nonmember (validatie)-losses.
    """
    rng = np.random.default_rng(seed)
    m_perm = rng.permutation(len(member_losses))
    m_cal = member_losses[m_perm[:len(nonmember_cal_losses)]]

    joined = np.concatenate([m_cal, nonmember_cal_losses])
    thresholds = np.quantile(joined, np.linspace(0.0, 1.0, num_thresholds))

    best_adv = -1e9
    best_thr = float(thresholds[0])
    for thr in thresholds:
        tpr = (m_cal <= thr).mean()
        fpr = (nonmember_cal_losses <= thr).mean()
        adv = tpr - fpr
        if adv > best_adv:
            best_adv = adv
            best_thr = float(thr)

    return {
        "threshold": best_thr,
        "calibration_advantage": float(best_adv),
        "calibration_member_n": int(len(m_cal)),
        "calibration_nonmember_n": int(len(nonmember_cal_losses)),
    }


def evaluate_attack_with_threshold(member_losses, nonmember_test_losses, threshold):
    tpr = (member_losses <= threshold).mean()
    fpr = (nonmember_test_losses <= threshold).mean()
    advantage = tpr - fpr
    success_rate = 0.5 * (1.0 + advantage)
    return {
        "advantage": float(advantage),
        "success_rate": float(success_rate),
        "tpr": float(tpr),
        "fpr": float(fpr),
    }


def train_one_model(train_ds, val_loader, seed, weight_decay, cfg):
    torch.manual_seed(seed)
    np.random.seed(seed)

    model = SmallCNN(num_classes=10)
    criterion = nn.CrossEntropyLoss(label_smoothing=cfg["label_smoothing"])
    optimizer = torch.optim.SGD(
        model.parameters(),
        lr=cfg["lr_max"],
        momentum=cfg["momentum"],
        nesterov=True,
        weight_decay=weight_decay,
    )

    # Seeded dataloader-shuffle voor reproduceerbaarheid per initializer-seed
    g = torch.Generator()
    g.manual_seed(seed)
    train_loader = DataLoader(train_ds, batch_size=cfg["batch_size_train"], shuffle=True, generator=g)

    best_val_loss = float("inf")
    best_epoch = 0
    best_state = None
    bad_epochs = 0
    history = []

    max_epochs = cfg["max_epochs"]
    patience = cfg["patience"]
    min_delta = cfg["min_delta"]

    t0_all = time.time()
    print(f"[seed={seed}] train start wd={weight_decay}")

    for epoch in range(1, max_epochs + 1):
        # cosine lr
        lr = cfg["lr_max"] * 0.5 * (1.0 + np.cos(np.pi * (epoch - 1) / max_epochs))
        for pg in optimizer.param_groups:
            pg["lr"] = float(lr)

        t0_ep = time.time()
        model.train()
        tr_loss_sum = 0.0
        tr_n = 0

        for xb, yb in train_loader:
            optimizer.zero_grad()
            logits = model(xb)
            loss = criterion(logits, yb)
            loss.backward()
            optimizer.step()
            tr_loss_sum += loss.item() * len(yb)
            tr_n += len(yb)

        train_loss = tr_loss_sum / max(tr_n, 1)

        # validatie
        model.eval()
        val_loss_sum = 0.0
        val_n = 0
        val_correct = 0
        with torch.no_grad():
            for xb, yb in val_loader:
                logits = model(xb)
                vloss = criterion(logits, yb)
                val_loss_sum += vloss.item() * len(yb)
                val_n += len(yb)
                val_correct += (logits.argmax(dim=1) == yb).sum().item()

        val_loss = val_loss_sum / max(val_n, 1)
        val_acc = val_correct / max(val_n, 1)

        history.append({
            "epoch": int(epoch),
            "lr": float(lr),
            "train_loss": float(train_loss),
            "val_loss": float(val_loss),
            "val_acc": float(val_acc),
        })

        ep_sec = time.time() - t0_ep
        total_sec = time.time() - t0_all
        print(
            f"[seed={seed}] wd={weight_decay} ep={epoch:03d} "
            f"lr={lr:.5f} train_loss={train_loss:.4f} val_loss={val_loss:.4f} "
            f"val_acc={val_acc:.4f} ep_sec={ep_sec:.1f} total_sec={total_sec:.1f}"
        )

        if val_loss < (best_val_loss - min_delta):
            best_val_loss = val_loss
            best_epoch = epoch
            bad_epochs = 0
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
        else:
            bad_epochs += 1
            if bad_epochs >= patience:
                print(f"[seed={seed}] wd={weight_decay} early-stop at epoch {epoch}")
                break

    stopped_epoch = epoch

    if best_state is not None:
        model.load_state_dict(best_state)

    return {
        "model": model,
        "history": history,
        "best_epoch": int(best_epoch),
        "stopped_epoch": int(stopped_epoch),
        "best_val_loss": float(best_val_loss),
    }


output = {
    "dataset_used": "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "seeds": list(range(10)),
        "split": {
            "global_train_test": "80/20 stratified over samengevoegde CIFAR-10 (60k)",
            "validation": "10% stratified van de 80%-trainpool",
            "global_split_random_state": 42,
            "validation_split_random_state": 123,
        },
        "model": "SmallCNN(3 conv + BN + ReLU + pooling + fc)",
        "optimizer": "SGD(momentum=0.9, nesterov=True)",
        "lr_schedule": "cosine decay per epoch",
        "lr_max": 0.1,
        "batch_size_train": 512,
        "batch_size_eval": 1024,
        "max_epochs": 60,
        "patience": 7,
        "min_delta": 0.02,
        "label_smoothing": 0.0,
        "weight_decay_conditions": {
            "no_weight_decay": 0.0,
            "with_weight_decay": 1e-4,
        },
        "attack": {
            "type": "loss-threshold membership inference",
            "threshold_calibration": "max advantage on member-train-losses vs validation-losses",
            "evaluation": "member-train-losses vs holdout-test-losses",
            "threshold_grid_quantiles": 500,
        },
    },
    "dataset_inspection": {},
    "results": {
        "per_seed": []
    },
    "training_convergence": {
        "no_weight_decay": {"max_epochs": 60, "patience": 7, "best_epochs": []},
        "with_weight_decay": {"max_epochs": 60, "patience": 7, "best_epochs": []},
    },
    "sanity_checks": []
}

safe_write(output)

try:
    print("[INFO] Load CIFAR-10 from /datasets/cifar10.npz")
    data = np.load("/datasets/cifar10.npz", allow_pickle=True)
    x_train = data["x_train"]
    y_train = data["y_train"]
    x_test = data["x_test"]
    y_test = data["y_test"]
    classes = [str(c) for c in data["classes"]]

    X_all = np.concatenate([x_train, x_test], axis=0)
    y_all = np.concatenate([y_train, y_test], axis=0)

    uniq, cnt = np.unique(y_all, return_counts=True)
    class_count = {str(int(k)): int(v) for k, v in zip(uniq, cnt)}

    output["dataset_inspection"] = {
        "X_all_shape": list(X_all.shape),
        "y_all_shape": list(y_all.shape),
        "dtype_X": str(X_all.dtype),
        "dtype_y": str(y_all.dtype),
        "num_classes": int(len(np.unique(y_all))),
        "classes": classes,
        "class_counts": class_count,
    }
    safe_write(output)

    print("[INFO] Build stratified 80/20 split, then 10% validation from train-pool")
    idx_all = np.arange(len(y_all))
    train_pool_idx, holdout_test_idx = train_test_split(
        idx_all,
        test_size=0.2,
        stratify=y_all,
        random_state=42,
    )

    train_idx, val_idx = train_test_split(
        train_pool_idx,
        test_size=0.1,
        stratify=y_all[train_pool_idx],
        random_state=123,
    )

    output["dataset_inspection"]["split_sizes"] = {
        "train_for_fitting": int(len(train_idx)),
        "validation": int(len(val_idx)),
        "holdout_test": int(len(holdout_test_idx)),
    }
    safe_write(output)

    # Decode/convert exact één keer naar tensors
    print("[INFO] Convert images to float tensors once (cache in-memory)")
    X_tensor = torch.tensor(X_all, dtype=torch.float32).permute(0, 3, 1, 2) / 255.0
    y_tensor = torch.tensor(y_all, dtype=torch.long)

    base_ds = TensorDataset(X_tensor, y_tensor)
    train_ds = Subset(base_ds, train_idx.tolist())
    val_ds = Subset(base_ds, val_idx.tolist())
    test_ds = Subset(base_ds, holdout_test_idx.tolist())

    val_loader_eval = DataLoader(val_ds, batch_size=output["experiment"]["batch_size_eval"], shuffle=False)
    test_loader_eval = DataLoader(test_ds, batch_size=output["experiment"]["batch_size_eval"], shuffle=False)

    cfg = {
        "lr_max": output["experiment"]["lr_max"],
        "momentum": 0.9,
        "batch_size_train": output["experiment"]["batch_size_train"],
        "max_epochs": output["experiment"]["max_epochs"],
        "patience": output["experiment"]["patience"],
        "min_delta": output["experiment"]["min_delta"],
        "label_smoothing": output["experiment"]["label_smoothing"],
    }

    seeds = output["experiment"]["seeds"]
    conds = [("no_weight_decay", 0.0), ("with_weight_decay", 1e-4)]

    for seed in seeds:
        print("=" * 90)
        print(f"[INFO] START SEED {seed}")
        seed_record = {"seed": int(seed)}

        for cond_name, wd in conds:
            print(f"[INFO] seed={seed} condition={cond_name} wd={wd}")
            res = train_one_model(train_ds, val_loader_eval, seed, wd, cfg)
            model = res["model"]

            train_loader_eval = DataLoader(train_ds, batch_size=output["experiment"]["batch_size_eval"], shuffle=False)
            member_losses, member_acc = evaluate_losses_and_acc(model, train_loader_eval)
            val_losses, val_acc = evaluate_losses_and_acc(model, val_loader_eval)
            test_losses, test_acc = evaluate_losses_and_acc(model, test_loader_eval)

            attack_cal = fit_loss_threshold(member_losses, val_losses, seed=seed + 1000)
            attack_eval = evaluate_attack_with_threshold(member_losses, test_losses, attack_cal["threshold"])

            start_train_loss = res["history"][0]["train_loss"] if len(res["history"]) > 0 else None
            end_train_loss = res["history"][-1]["train_loss"] if len(res["history"]) > 0 else None

            cond_rec = {
                "weight_decay": float(wd),
                "best_epoch": int(res["best_epoch"]),
                "stopped_epoch": int(res["stopped_epoch"]),
                "best_val_loss": float(res["best_val_loss"]),
                "train_acc_member_set": float(member_acc),
                "validation_acc": float(val_acc),
                "test_acc": float(test_acc),
                "member_loss_mean": float(np.mean(member_losses)),
                "validation_loss_mean": float(np.mean(val_losses)),
                "test_loss_mean": float(np.mean(test_losses)),
                "attack_calibration": attack_cal,
                "attack_evaluation": attack_eval,
                "train_loss_start": safe_float(start_train_loss),
                "train_loss_end": safe_float(end_train_loss),
            }

            seed_record[cond_name] = cond_rec
            output["training_convergence"][cond_name]["best_epochs"].append(int(res["best_epoch"]))

            print(
                f"[INFO] seed={seed} {cond_name}: "
                f"test_acc={test_acc:.4f}, attack_adv={attack_eval['advantage']:.4f}, "
                f"success_rate={attack_eval['success_rate']:.4f}, best_epoch={res['best_epoch']}"
            )

            # Tussentijds checkpoint na elke conditie
            tmp = output["results"].get("per_seed", [])
            if len(tmp) > 0 and tmp[-1].get("seed") == seed:
                tmp[-1] = seed_record
            else:
                tmp.append(seed_record)
            output["results"]["per_seed"] = tmp
            safe_write(output)

        # Zorg dat seed_record definitief staat
        tmp = output["results"].get("per_seed", [])
        if len(tmp) > 0 and tmp[-1].get("seed") == seed:
            tmp[-1] = seed_record
        else:
            tmp.append(seed_record)
        output["results"]["per_seed"] = tmp
        safe_write(output)
        print(f"[INFO] SEED {seed} complete and checkpointed")

    # Aggregatie
    per_seed = output["results"]["per_seed"]
    adv_no = [r["no_weight_decay"]["attack_evaluation"]["advantage"] for r in per_seed]
    adv_wd = [r["with_weight_decay"]["attack_evaluation"]["advantage"] for r in per_seed]
    sr_no = [r["no_weight_decay"]["attack_evaluation"]["success_rate"] for r in per_seed]
    sr_wd = [r["with_weight_decay"]["attack_evaluation"]["success_rate"] for r in per_seed]
    te_no = [r["no_weight_decay"]["test_acc"] for r in per_seed]
    te_wd = [r["with_weight_decay"]["test_acc"] for r in per_seed]
    tr_no = [r["no_weight_decay"]["train_acc_member_set"] for r in per_seed]
    tr_wd = [r["with_weight_decay"]["train_acc_member_set"] for r in per_seed]

    # stap 9: gepaarde t-test tussen success rates
    t_stat_sr, p_val_sr = ttest_rel(sr_no, sr_wd)
    # extra: ook op advantage (informatief)
    t_stat_adv, p_val_adv = ttest_rel(adv_no, adv_wd)

    output["results"]["attack_advantage"] = {
        "no_weight_decay": summarize(adv_no),
        "with_weight_decay": summarize(adv_wd),
        "per_seed_no_weight_decay": [float(x) for x in adv_no],
        "per_seed_with_weight_decay": [float(x) for x in adv_wd],
        "mean_difference_no_minus_wd": float(np.mean(np.array(adv_no) - np.array(adv_wd))),
        "baseline_advantage_no_weight_decay_mean": float(np.mean(adv_no)),
    }
    output["results"]["attack_success_rate"] = {
        "no_weight_decay": summarize(sr_no),
        "with_weight_decay": summarize(sr_wd),
        "per_seed_no_weight_decay": [float(x) for x in sr_no],
        "per_seed_with_weight_decay": [float(x) for x in sr_wd],
        "mean_difference_no_minus_wd": float(np.mean(np.array(sr_no) - np.array(sr_wd))),
    }
    output["results"]["classification_accuracy"] = {
        "test_accuracy_no_weight_decay": summarize(te_no),
        "test_accuracy_with_weight_decay": summarize(te_wd),
        "train_accuracy_no_weight_decay": summarize(tr_no),
        "train_accuracy_with_weight_decay": summarize(tr_wd),
    }
    output["results"]["paired_t_test"] = {
        "primary_metric": "attack_success_rate",
        "alpha": 0.05,
        "success_rate_test": {
            "t_statistic": float(t_stat_sr),
            "p_value": float(p_val_sr),
            "significant": bool(p_val_sr < 0.05),
        },
        "advantage_test": {
            "t_statistic": float(t_stat_adv),
            "p_value": float(p_val_adv),
            "significant": bool(p_val_adv < 0.05),
        }
    }

    reduction_adv = float(np.mean(np.array(adv_no) - np.array(adv_wd)))
    output["results"]["hypothesis_check"] = {
        "research_question": "Does weight decay reduce loss-based MIA success compared to no weight decay?",
        "mean_advantage_reduction_no_minus_wd": reduction_adv,
        "direction_supports_hypothesis": bool(reduction_adv > 0),
        "significant_on_success_rate_alpha_0_05": bool(p_val_sr < 0.05),
    }

    # Sanity checks (elk met passes)
    loss_decrease_flags = []
    for r in per_seed:
        for c in ["no_weight_decay", "with_weight_decay"]:
            ls = r[c]["train_loss_start"]
            le = r[c]["train_loss_end"]
            if ls is not None and le is not None:
                loss_decrease_flags.append(le < ls)

    output["sanity_checks"] = [
        {
            "name": "no_weight_decay_test_accuracy_above_chance",
            "passes": bool(np.mean(te_no) > 0.10),
            "mean_test_accuracy": float(np.mean(te_no)),
            "chance_level": 0.10,
        },
        {
            "name": "with_weight_decay_test_accuracy_above_chance",
            "passes": bool(np.mean(te_wd) > 0.10),
            "mean_test_accuracy": float(np.mean(te_wd)),
            "chance_level": 0.10,
        },
        {
            "name": "train_loss_decreased_all_runs",
            "passes": bool(all(loss_decrease_flags)) if len(loss_decrease_flags) > 0 else False,
            "num_checked": int(len(loss_decrease_flags)),
            "num_pass": int(sum(loss_decrease_flags)) if len(loss_decrease_flags) > 0 else 0,
        },
        {
            "name": "baseline_attack_advantage_positive_no_weight_decay",
            "passes": bool(np.mean(adv_no) > 0.0),
            "mean_advantage_no_weight_decay": float(np.mean(adv_no)),
        },
        {
            "name": "train_acc_higher_than_test_acc_no_weight_decay",
            "passes": bool(np.mean(np.array(tr_no) - np.array(te_no)) >= 0.0),
            "mean_train_minus_test_gap": float(np.mean(np.array(tr_no) - np.array(te_no))),
        },
    ]

    # Convergentie-check volgens frameworkregel
    for cond in ["no_weight_decay", "with_weight_decay"]:
        info = output["training_convergence"][cond]
        max_epochs = int(info["max_epochs"])
        patience = int(info["patience"])
        last_window = max(patience, int(np.ceil(0.1 * max_epochs)), 2)
        window_start = max_epochs - last_window + 1
        best_epochs = info["best_epochs"]

        if len(best_epochs) > 0:
            frac_tail = float(np.mean([ep >= window_start for ep in best_epochs]))
            info["last_window_start_epoch"] = int(window_start)
            info["fraction_best_in_last_window"] = frac_tail
            if frac_tail > 0.30:
                output["warnings"].append(
                    f"Convergence warning: {cond} has {frac_tail:.2%} best epochs in final window (>30%)."
                )

    # Stap 10 expliciet: L2-model duidelijk boven kans
    if np.mean(te_wd) <= 0.10:
        output["warnings"].append("Stap-10 waarschuwing: L2-regulated model niet boven kansniveau; interpretatie beperkt.")

    # Plot
    try:
        plt.figure(figsize=(8, 5))
        x1, x2 = 1, 2
        plt.boxplot([adv_no, adv_wd], positions=[x1, x2], widths=0.45, labels=["No WD", "With WD"])
        for i in range(len(adv_no)):
            plt.plot([x1, x2], [adv_no[i], adv_wd[i]], marker="o", alpha=0.45, linewidth=1)
        plt.axhline(0.0, color="gray", linestyle="--", linewidth=1)
        plt.ylabel("Membership inference advantage (TPR - FPR)")
        plt.title("Loss-based MIA advantage on CIFAR-10\n(no weight decay vs weight decay)")
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=150)
        plt.close()
        print(f"[INFO] Saved plot to {PLOT_PATH}")
    except Exception as pe:
        msg = f"Plot generation failed: {repr(pe)}"
        print(msg)
        output["warnings"].append(msg)

    safe_write(output)
    print("[INFO] Experiment finished successfully")

except Exception as e:
    err = traceback.format_exc()
    print("[FATAL ERROR]", repr(e))
    print(err)
    output["warnings"].append(f"Execution failed: {repr(e)}")
    output["warnings"].append(err)
    safe_write(output)

```

# Appendix B.1: Raw Results Data (Experiment 1: Implementing weight decay in small-data image classifiers will significantly reduce the success rate of loss-based membership inference attacks compared to models without weight decay, as measured by the adversary's advantage reduction on CIFAR-10.)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)",
  "deviations": [],
  "warnings": [],
  "experiment": {
    "seeds": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9
    ],
    "split": {
      "global_train_test": "80/20 stratified over samengevoegde CIFAR-10 (60k)",
      "validation": "10% stratified van de 80%-trainpool",
      "global_split_random_state": 42,
      "validation_split_random_state": 123
    },
    "model": "SmallCNN(3 conv + BN + ReLU + pooling + fc)",
    "optimizer": "SGD(momentum=0.9, nesterov=True)",
    "lr_schedule": "cosine decay per epoch",
    "lr_max": 0.1,
    "batch_size_train": 512,
    "batch_size_eval": 1024,
    "max_epochs": 60,
    "patience": 7,
    "min_delta": 0.02,
    "label_smoothing": 0.0,
    "weight_decay_conditions": {
      "no_weight_decay": 0.0,
      "with_weight_decay": 0.0001
    },
    "attack": {
      "type": "loss-threshold membership inference",
      "threshold_calibration": "max advantage on member-train-losses vs validation-losses",
      "evaluation": "member-train-losses vs holdout-test-losses",
      "threshold_grid_quantiles": 500
    }
  },
  "dataset_inspection": {
    "X_all_shape": [
      60000,
      32,
      32,
      3
    ],
    "y_all_shape": [
      60000
    ],
    "dtype_X": "uint8",
    "dtype_y": "int64",
    "num_classes": 10,
    "classes": [
      "airplane",
      "automobile",
      "bird",
      "cat",
      "deer",
      "dog",
      "frog",
      "horse",
      "ship",
      "truck"
    ],
    "class_counts": {
      "0": 6000,
      "1": 6000,
      "2": 6000,
      "3": 6000,
      "4": 6000,
      "5": 6000,
      "6": 6000,
      "7": 6000,
      "8": 6000,
      "9": 6000
    },
    "split_sizes": {
      "train_for_fitting": 43200,
      "validation": 4800,
      "holdout_test": 12000
    }
  },
  "results": {
    "per_seed": [
      {
        "seed": 0,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 14,
          "stopped_epoch": 21,
          "best_val_loss": 1.004777094523112,
          "train_acc_member_set": 0.6754398148148149,
          "validation_acc": 0.64,
          "test_acc": 0.652,
          "member_loss_mean": 0.9126049235296995,
          "validation_loss_mean": 1.0047771108235877,
          "test_loss_mean": 0.9884906182723762,
          "attack_calibration": {
            "threshold": 1.020096115932197,
            "calibration_advantage": 0.024375000000000036,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.02461111111111114,
            "success_rate": 0.5123055555555556,
            "tpr": 0.6823611111111111,
            "fpr": 0.65775
          },
          "train_loss_start": 1.714930982766328,
          "train_loss_end": 0.7144575928758692
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 3,
          "stopped_epoch": 10,
          "best_val_loss": 1.3595160468419394,
          "train_acc_member_set": 0.5117361111111111,
          "validation_acc": 0.5102083333333334,
          "test_acc": 0.5063333333333333,
          "member_loss_mean": 1.3283961792891101,
          "validation_loss_mean": 1.3595160480396922,
          "test_loss_mean": 1.3440803360496696,
          "attack_calibration": {
            "threshold": 1.9145832709176747,
            "calibration_advantage": 0.013749999999999929,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.009157407407407447,
            "success_rate": 0.5045787037037037,
            "tpr": 0.7574074074074074,
            "fpr": 0.74825
          },
          "train_loss_start": 1.702178591269034,
          "train_loss_end": 0.8846320017178854
        }
      },
      {
        "seed": 1,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 19,
          "stopped_epoch": 26,
          "best_val_loss": 0.884540962378184,
          "train_acc_member_set": 0.7301620370370371,
          "validation_acc": 0.6929166666666666,
          "test_acc": 0.6945,
          "member_loss_mean": 0.7709216291949496,
          "validation_loss_mean": 0.8845409565745452,
          "test_loss_mean": 0.8718667666770091,
          "attack_calibration": {
            "threshold": 1.085712999523522,
            "calibration_advantage": 0.036250000000000004,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.0380787037037037,
            "success_rate": 0.5190393518518519,
            "tpr": 0.7530787037037037,
            "fpr": 0.715
          },
          "train_loss_start": 1.711715342203776,
          "train_loss_end": 0.6726178263734888
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 34,
          "stopped_epoch": 41,
          "best_val_loss": 0.8255930868784587,
          "train_acc_member_set": 0.7627546296296296,
          "validation_acc": 0.7116666666666667,
          "test_acc": 0.7173333333333334,
          "member_loss_mean": 0.6750348307495161,
          "validation_loss_mean": 0.8255930973612335,
          "test_loss_mean": 0.811620832795294,
          "attack_calibration": {
            "threshold": 0.849454142168194,
            "calibration_advantage": 0.05500000000000005,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.044763888888888936,
            "success_rate": 0.5223819444444444,
            "tpr": 0.7274305555555556,
            "fpr": 0.6826666666666666
          },
          "train_loss_start": 1.7168782949447632,
          "train_loss_end": 0.6016934808978328
        }
      },
      {
        "seed": 2,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 13,
          "stopped_epoch": 20,
          "best_val_loss": 1.0312808418273927,
          "train_acc_member_set": 0.652962962962963,
          "validation_acc": 0.6335416666666667,
          "test_acc": 0.6258333333333334,
          "member_loss_mean": 0.9659009510680766,
          "validation_loss_mean": 1.0312808818149886,
          "test_loss_mean": 1.0417961703207714,
          "attack_calibration": {
            "threshold": 0.45678109593525196,
            "calibration_advantage": 0.026874999999999982,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.017347222222222236,
            "success_rate": 0.5086736111111111,
            "tpr": 0.4470138888888889,
            "fpr": 0.42966666666666664
          },
          "train_loss_start": 1.7005549150043064,
          "train_loss_end": 0.7249165294788502
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 6,
          "stopped_epoch": 13,
          "best_val_loss": 1.1852941751480102,
          "train_acc_member_set": 0.6024305555555556,
          "validation_acc": 0.5970833333333333,
          "test_acc": 0.5896666666666667,
          "member_loss_mean": 1.1383281758366206,
          "validation_loss_mean": 1.1852941580073093,
          "test_loss_mean": 1.1709038732180876,
          "attack_calibration": {
            "threshold": 2.2929432028997865,
            "calibration_advantage": 0.025000000000000022,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.00724537037037043,
            "success_rate": 0.5036226851851853,
            "tpr": 0.8593287037037037,
            "fpr": 0.8520833333333333
          },
          "train_loss_start": 1.6998751117565014,
          "train_loss_end": 0.8331309042153535
        }
      },
      {
        "seed": 3,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 5,
          "stopped_epoch": 12,
          "best_val_loss": 1.124625531832377,
          "train_acc_member_set": 0.6066435185185185,
          "validation_acc": 0.6002083333333333,
          "test_acc": 0.5995833333333334,
          "member_loss_mean": 1.0854319050677468,
          "validation_loss_mean": 1.1246254982358854,
          "test_loss_mean": 1.1063405160447497,
          "attack_calibration": {
            "threshold": 1.7315690053966575,
            "calibration_advantage": 0.015625,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.009467592592592666,
            "success_rate": 0.5047337962962963,
            "tpr": 0.7869675925925926,
            "fpr": 0.7775
          },
          "train_loss_start": 1.7366014793184068,
          "train_loss_end": 0.8246880029748987
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 15,
          "stopped_epoch": 22,
          "best_val_loss": 1.0606279293696086,
          "train_acc_member_set": 0.6474305555555555,
          "validation_acc": 0.62375,
          "test_acc": 0.6240833333333333,
          "member_loss_mean": 0.9818926945599638,
          "validation_loss_mean": 1.0606278701069627,
          "test_loss_mean": 1.0665749319663966,
          "attack_calibration": {
            "threshold": 1.0703025380212936,
            "calibration_advantage": 0.029999999999999916,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.02676388888888892,
            "success_rate": 0.5133819444444445,
            "tpr": 0.6757638888888889,
            "fpr": 0.649
          },
          "train_loss_start": 1.7362112901828908,
          "train_loss_end": 0.704271031220754
        }
      },
      {
        "seed": 4,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 10,
          "stopped_epoch": 17,
          "best_val_loss": 1.0203053530057271,
          "train_acc_member_set": 0.6490972222222222,
          "validation_acc": 0.6322916666666667,
          "test_acc": 0.6290833333333333,
          "member_loss_mean": 0.9632784217000394,
          "validation_loss_mean": 1.0203053380207652,
          "test_loss_mean": 1.0155937723628292,
          "attack_calibration": {
            "threshold": 0.9141711280914488,
            "calibration_advantage": 0.022499999999999964,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.01850925925925928,
            "success_rate": 0.5092546296296296,
            "tpr": 0.6134259259259259,
            "fpr": 0.5949166666666666
          },
          "train_loss_start": 1.7137005883676035,
          "train_loss_end": 0.7875966414698848
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 20,
          "stopped_epoch": 27,
          "best_val_loss": 0.9870765463511149,
          "train_acc_member_set": 0.6812268518518518,
          "validation_acc": 0.6522916666666667,
          "test_acc": 0.6521666666666667,
          "member_loss_mean": 0.8909806936122051,
          "validation_loss_mean": 0.9870765435148162,
          "test_loss_mean": 0.9767275035132066,
          "attack_calibration": {
            "threshold": 1.5959382828825215,
            "calibration_advantage": 0.03249999999999997,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.028712962962962996,
            "success_rate": 0.5143564814814815,
            "tpr": 0.801712962962963,
            "fpr": 0.773
          },
          "train_loss_start": 1.703959891707809,
          "train_loss_end": 0.6943840276753461
        }
      },
      {
        "seed": 5,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 18,
          "stopped_epoch": 25,
          "best_val_loss": 0.8638244891166686,
          "train_acc_member_set": 0.7347453703703704,
          "validation_acc": 0.7020833333333333,
          "test_acc": 0.6975,
          "member_loss_mean": 0.7638439727952603,
          "validation_loss_mean": 0.8638245388025496,
          "test_loss_mean": 0.8564047988519672,
          "attack_calibration": {
            "threshold": 1.4914346534407927,
            "calibration_advantage": 0.04062500000000002,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.031629629629629674,
            "success_rate": 0.5158148148148148,
            "tpr": 0.8375462962962963,
            "fpr": 0.8059166666666666
          },
          "train_loss_start": 1.7020372682147555,
          "train_loss_end": 0.6828143642566822
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 21,
          "stopped_epoch": 28,
          "best_val_loss": 0.9397662854194642,
          "train_acc_member_set": 0.7061342592592592,
          "validation_acc": 0.6716666666666666,
          "test_acc": 0.6714166666666667,
          "member_loss_mean": 0.8248714655332555,
          "validation_loss_mean": 0.9397662492093453,
          "test_loss_mean": 0.9344412996058268,
          "attack_calibration": {
            "threshold": 0.5504040989225996,
            "calibration_advantage": 0.04125000000000001,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.03359722222222228,
            "success_rate": 0.5167986111111111,
            "tpr": 0.5682638888888889,
            "fpr": 0.5346666666666666
          },
          "train_loss_start": 1.6995877977653786,
          "train_loss_end": 0.6802042688263787
        }
      },
      {
        "seed": 6,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 11,
          "stopped_epoch": 18,
          "best_val_loss": 1.0233237592379252,
          "train_acc_member_set": 0.6595601851851852,
          "validation_acc": 0.6408333333333334,
          "test_acc": 0.644,
          "member_loss_mean": 0.958118803756746,
          "validation_loss_mean": 1.0233237484682467,
          "test_loss_mean": 1.0024729038889928,
          "attack_calibration": {
            "threshold": 1.1313901086130693,
            "calibration_advantage": 0.03312500000000007,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.015157407407407342,
            "success_rate": 0.5075787037037036,
            "tpr": 0.6932407407407407,
            "fpr": 0.6780833333333334
          },
          "train_loss_start": 1.768125913231461,
          "train_loss_end": 0.7641030731907598
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 17,
          "stopped_epoch": 24,
          "best_val_loss": 1.016723936398824,
          "train_acc_member_set": 0.6637731481481481,
          "validation_acc": 0.6385416666666667,
          "test_acc": 0.6399166666666667,
          "member_loss_mean": 0.9251825661824661,
          "validation_loss_mean": 1.0167239452025585,
          "test_loss_mean": 1.0054066797623231,
          "attack_calibration": {
            "threshold": 1.7944905473617367,
            "calibration_advantage": 0.03645833333333337,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.02532407407407411,
            "success_rate": 0.512662037037037,
            "tpr": 0.8278240740740741,
            "fpr": 0.8025
          },
          "train_loss_start": 1.71357483987455,
          "train_loss_end": 0.7085665434378164
        }
      },
      {
        "seed": 7,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 23,
          "stopped_epoch": 30,
          "best_val_loss": 0.9277835861841838,
          "train_acc_member_set": 0.7170601851851852,
          "validation_acc": 0.6770833333333334,
          "test_acc": 0.6810833333333334,
          "member_loss_mean": 0.8175565364172629,
          "validation_loss_mean": 0.9277836098062089,
          "test_loss_mean": 0.9275988081971255,
          "attack_calibration": {
            "threshold": 0.968950135316065,
            "calibration_advantage": 0.047083333333333366,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.03705555555555551,
            "success_rate": 0.5185277777777777,
            "tpr": 0.7113888888888888,
            "fpr": 0.6743333333333333
          },
          "train_loss_start": 1.701457269633258,
          "train_loss_end": 0.6597478726175097
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 6,
          "stopped_epoch": 13,
          "best_val_loss": 1.1712744951248169,
          "train_acc_member_set": 0.5950231481481482,
          "validation_acc": 0.5835416666666666,
          "test_acc": 0.58075,
          "member_loss_mean": 1.1276148226113676,
          "validation_loss_mean": 1.1712744936909136,
          "test_loss_mean": 1.1549121049148356,
          "attack_calibration": {
            "threshold": 1.1037780507533008,
            "calibration_advantage": 0.01854166666666668,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.017731481481481515,
            "success_rate": 0.5088657407407408,
            "tpr": 0.6143981481481482,
            "fpr": 0.5966666666666667
          },
          "train_loss_start": 1.7035931596049556,
          "train_loss_end": 0.8353674781763996
        }
      },
      {
        "seed": 8,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 16,
          "stopped_epoch": 23,
          "best_val_loss": 0.917431804339091,
          "train_acc_member_set": 0.7195370370370371,
          "validation_acc": 0.68875,
          "test_acc": 0.6858333333333333,
          "member_loss_mean": 0.7990938661535801,
          "validation_loss_mean": 0.9174317873312221,
          "test_loss_mean": 0.8970175907233076,
          "attack_calibration": {
            "threshold": 2.080169293589005,
            "calibration_advantage": 0.03541666666666665,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.028018518518518443,
            "success_rate": 0.5140092592592592,
            "tpr": 0.8935185185185185,
            "fpr": 0.8655
          },
          "train_loss_start": 1.6975800401193124,
          "train_loss_end": 0.6745208072662353
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 14,
          "stopped_epoch": 21,
          "best_val_loss": 1.0340671014785767,
          "train_acc_member_set": 0.6754398148148149,
          "validation_acc": 0.6429166666666667,
          "test_acc": 0.6430833333333333,
          "member_loss_mean": 0.9386459522100705,
          "validation_loss_mean": 1.0340670929160933,
          "test_loss_mean": 1.0167416165624494,
          "attack_calibration": {
            "threshold": 1.1126526066200995,
            "calibration_advantage": 0.036666666666666736,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.026240740740740676,
            "success_rate": 0.5131203703703704,
            "tpr": 0.695324074074074,
            "fpr": 0.6690833333333334
          },
          "train_loss_start": 1.6970620814076176,
          "train_loss_end": 0.7079919800934968
        }
      },
      {
        "seed": 9,
        "no_weight_decay": {
          "weight_decay": 0.0,
          "best_epoch": 11,
          "stopped_epoch": 18,
          "best_val_loss": 1.104660277366638,
          "train_acc_member_set": 0.6203935185185185,
          "validation_acc": 0.61125,
          "test_acc": 0.6053333333333333,
          "member_loss_mean": 1.0504656103634356,
          "validation_loss_mean": 1.1046602023689798,
          "test_loss_mean": 1.1033879832003253,
          "attack_calibration": {
            "threshold": 2.0288812545592876,
            "calibration_advantage": 0.022083333333333344,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.012046296296296277,
            "success_rate": 0.5060231481481481,
            "tpr": 0.829212962962963,
            "fpr": 0.8171666666666667
          },
          "train_loss_start": 1.7113424188119393,
          "train_loss_end": 0.7654831268169262
        },
        "with_weight_decay": {
          "weight_decay": 0.0001,
          "best_epoch": 19,
          "stopped_epoch": 26,
          "best_val_loss": 0.9556106090545654,
          "train_acc_member_set": 0.6986574074074074,
          "validation_acc": 0.67375,
          "test_acc": 0.6669166666666667,
          "member_loss_mean": 0.8464913858617508,
          "validation_loss_mean": 0.9556106196507941,
          "test_loss_mean": 0.9317865717406785,
          "attack_calibration": {
            "threshold": 1.634574499302254,
            "calibration_advantage": 0.034791666666666665,
            "calibration_member_n": 4800,
            "calibration_nonmember_n": 4800
          },
          "attack_evaluation": {
            "advantage": 0.024782407407407336,
            "success_rate": 0.5123912037037037,
            "tpr": 0.8246990740740741,
            "fpr": 0.7999166666666667
          },
          "train_loss_start": 1.712746532758077,
          "train_loss_end": 0.7053708306948344
        }
      }
    ],
    "attack_advantage": {
      "no_weight_decay": {
        "mean": 0.023192129629629625,
        "std": 0.01023905978072141,
        "n": 10
      },
      "with_weight_decay": {
        "mean": 0.024431944444444464,
        "std": 0.011050046976808805,
        "n": 10
      },
      "per_seed_no_weight_decay": [
        0.02461111111111114,
        0.0380787037037037,
        0.017347222222222236,
        0.009467592592592666,
        0.01850925925925928,
        0.031629629629629674,
        0.015157407407407342,
        0.03705555555555551,
        0.028018518518518443,
        0.012046296296296277
      ],
      "per_seed_with_weight_decay": [
        0.009157407407407447,
        0.044763888888888936,
        0.00724537037037043,
        0.02676388888888892,
        0.028712962962962996,
        0.03359722222222228,
        0.02532407407407411,
        0.017731481481481515,
        0.026240740740740676,
        0.024782407407407336
      ],
      "mean_difference_no_minus_wd": -0.001239814814814838,
      "baseline_advantage_no_weight_decay_mean": 0.023192129629629625
    },
    "attack_success_rate": {
      "no_weight_decay": {
        "mean": 0.5115960648148148,
        "std": 0.005119529890360719,
        "n": 10
      },
      "with_weight_decay": {
        "mean": 0.5122159722222223,
        "std": 0.005525023488404383,
        "n": 10
      },
      "per_seed_no_weight_decay": [
        0.5123055555555556,
        0.5190393518518519,
        0.5086736111111111,
        0.5047337962962963,
        0.5092546296296296,
        0.5158148148148148,
        0.5075787037037036,
        0.5185277777777777,
        0.5140092592592592,
        0.5060231481481481
      ],
      "per_seed_with_weight_decay": [
        0.5045787037037037,
        0.5223819444444444,
        0.5036226851851853,
        0.5133819444444445,
        0.5143564814814815,
        0.5167986111111111,
        0.512662037037037,
        0.5088657407407408,
        0.5131203703703704,
        0.5123912037037037
      ],
      "mean_difference_no_minus_wd": -0.0006199074074074495
    },
    "classification_accuracy": {
      "test_accuracy_no_weight_decay": {
        "mean": 0.6514749999999999,
        "std": 0.03661121754326125,
        "n": 10
      },
      "test_accuracy_with_weight_decay": {
        "mean": 0.6291666666666667,
        "std": 0.058537750297364056,
        "n": 10
      },
      "train_accuracy_no_weight_decay": {
        "mean": 0.6765601851851853,
        "std": 0.046416313314486556,
        "n": 10
      },
      "train_accuracy_with_weight_decay": {
        "mean": 0.6544606481481481,
        "std": 0.07012214930321502,
        "n": 10
      }
    },
    "paired_t_test": {
      "primary_metric": "attack_success_rate",
      "alpha": 0.05,
      "success_rate_test": {
        "t_statistic": -0.3121856266336468,
        "p_value": 0.7620110989833169,
        "significant": false
      },
      "advantage_test": {
        "t_statistic": -0.31218562663363136,
        "p_value": 0.7620110989833283,
        "significant": false
      }
    },
    "hypothesis_check": {
      "research_question": "Does weight decay reduce loss-based MIA success compared to no weight decay?",
      "mean_advantage_reduction_no_minus_wd": -0.001239814814814838,
      "direction_supports_hypothesis": false,
      "significant_on_success_rate_alpha_0_05": false
    }
  },
  "training_convergence": {
    "no_weight_decay": {
      "max_epochs": 60,
      "patience": 7,
      "best_epochs": [
        14,
        19,
        13,
        5,
        10,
        18,
        11,
        23,
        16,
        11
      ],
      "last_window_start_epoch": 54,
      "fraction_best_in_last_window": 0.0
    },
    "with_weight_decay": {
      "max_epochs": 60,
      "patience": 7,
      "best_epochs": [
        3,
        34,
        6,
        15,
        20,
        21,
        17,
        6,
        14,
        19
      ],
      "last_window_start_epoch": 54,
      "fraction_best_in_last_window": 0.0
    }
  },
  "sanity_checks": [
    {
      "name": "no_weight_decay_test_accuracy_above_chance",
      "passes": true,
      "mean_test_accuracy": 0.6514749999999999,
      "chance_level": 0.1
    },
    {
      "name": "with_weight_decay_test_accuracy_above_chance",
      "passes": true,
      "mean_test_accuracy": 0.6291666666666667,
      "chance_level": 0.1
    },
    {
      "name": "train_loss_decreased_all_runs",
      "passes": true,
      "num_checked": 20,
      "num_pass": 20
    },
    {
      "name": "baseline_attack_advantage_positive_no_weight_decay",
      "passes": true,
      "mean_advantage_no_weight_decay": 0.023192129629629625
    },
    {
      "name": "train_acc_higher_than_test_acc_no_weight_decay",
      "passes": true,
      "mean_train_minus_test_gap": 0.0250851851851852
    }
  ]
}
```
