# How do weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks?

**Ghent University — Faculty of Engineering and Architecture**

**Autonomously generated research document**

Topic: Loss-based membership inference attacks against small-data image classifiers and the effect of weight decay and label smoothing
Number of sub-experiments: 3
Generated: 03 November 2026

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

This master's thesis investigates the impact of weight decay and label smoothing on the susceptibility of small-data image classifiers to loss-based membership inference attacks (MIAs). The study was motivated by concerns over the privacy vulnerabilities inherent in machine learning models, particularly when trained on limited data. Three sequential experiments were conducted: the first examined the effect of weight decay on model vulnerability, while subsequent experiments explored varying magnitudes of weight decay to determine any specific influence on adversary success rates. Despite initial hypotheses suggesting that weight decay would enhance defenses against MIAs, findings contradicted these expectations, showing a non-significant increase in adversary advantage with weight decay applied. Premature stopping and infrastructure failures made Experiments 2 and 3 inconclusive, leaving the weight-decay-strength relationship unresolved and label smoothing/combined regularization untested in this thesis execution. These results highlight the need for more robust investigational frameworks and suggest that weight decay alone may not provide the anticipated protective benefits in enhancing model privacy. Future research should focus on alternative or complementary strategies to fortify small-data classifiers against such inference attacks.

**Keywords:** Membership inference attacks, Weight decay, Small-data image classifiers, Privacy, Machine learning defensiveness

# Extended Abstract

## 1. Introduction

Membership inference attacks (MIAs) remain a significant privacy concern for machine learning models, particularly for small-data image classifiers known for their susceptibility to overfitting. This research investigates the efficacy of weight decay as a regularization method in mitigating such vulnerabilities, while label smoothing remains untested. The critical research question addressed is: How does weight decay affect the susceptibility of small-data image classifiers to loss-based membership inference attacks? The study operationalized this question through an autonomous AI research environment, crafting a staged experimental program aimed at testing the effects of weight decay on these vulnerabilities.

## 2. Methodology

The research employed three sequential experiments focusing solely on the potential of weight decay in reducing MIA vulnerability. Experiment 1 examined whether weight decay could lower adversary success rates using the CIFAR-10 dataset. Following Experiment 1, Experiment 2 explored multiple weight decay strengths to clarify their impact. Due to execution interruptions, Experiment 3 was initiated to further investigate the varied effects of weight decay magnitudes.

All experiments shared core protocols like data reuse, models, and training procedures from Experiment 1, aiming to specifically alter the factor under study, which was the weight decay magnitude. Due to technical issues, such as a Docker API connection error, Experiment 3 did not reach completion, and thus, no conclusive results could be gathered from experiments 2 and 3.

## 3. Results

In Experiment 1, models without weight decay demonstrated a mean attack advantage of 0.02319, while those with weight decay showed a slightly higher mean attack advantage of 0.02443. Statistical analysis using paired t-tests indicated the difference was not significant, undermining the hypothesis that weight decay would mitigate the success of loss-based MIAs. The experiments did not provide definitive data regarding varying weight decay strengths due to the incomplete execution of Experiments 2 and 3.

## 4. Discussion and Conclusion

The initial hypothesis — that weight decay would significantly reduce an adversary's success in MIAs — was rejected. Contrary to expectations, there was a slight increase in adversary advantage with weight decay, though it was not statistically significant. The inconclusive nature of Experiments 2 and 3 leaves the effect of different magnitudes of weight decay unresolved. Additionally, the planned exploration of label smoothing and synergistic effects with weight decay was not executed.

These findings suggest that weight decay, as tested, does not significantly enhance the robustness of small-data image classifiers against membership inference attacks. This necessitates the exploration of alternative or complementary defensive strategies, potentially including label smoothing and more complex regularization techniques or model architectures. Future research should aim to validate these approaches under varied conditions and resolve the technical hindrances faced, thereby advancing the privacy and security of machine learning models operating in sensitive domains.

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

- **MIAs** — Membership Inference Attacks
- **AUC** — Area Under the Curve
- **TPR** — True Positive Rate
- **FPR** — False Positive Rate
- **TL** — Transfer Learning
- **DNN** — Deep Neural Network
- **ASR** — Adversary's Success Rate

# Chapter 1: Introduction

Membership inference attacks (MIAs) pose pressing privacy challenges for machine learning models, particularly small-data image classifiers, as evidenced by multiple studies such as Shokri et al. (2017) and Kaya et al. (2020). Recognizing the inherent susceptibility of these classifiers to overfitting, and thereby to MIAs, this research interrogates the efficacy of regular methods like weight decay and label smoothing in bolstering model defenses. The increasing reliance on deep learning technologies across diverse applications necessitates an urgent examination of these vulnerabilities. Mitigating MIAs without significant detriment to performance is critical for the widespread adoption of machine learning models in sensitive domains.

This study was conducted entirely within an autonomous AI research framework, encompassing hypothesis generation, experimentation, and data interpretation. This autonomous approach enables a systematic examination of the research question: How do weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks?

The experimental program was designed with three progressively interlinked hypotheses to assess the effects of weight decay and label smoothing on MIA vulnerability. The initial hypothesis investigated the ability of weight decay to reduce adversary success rates, serving as a baseline. The subsequent hypothesis introduced label smoothing as an alternative regularization strategy, hypothesizing that it might be less effective compared to weight decay. Finally, the third hypothesis explored whether the combination of these techniques would provide enhanced protection against MIAs compared to their isolated effects. This staged experimentation ensured an adaptive research process, influenced by results attained in preceding trials. For instance, following unanticipated outcomes in Experiment 1, where weight decay increased rather than decreased MIA susceptibility, subsequent experiments were modified to test varying weight decay strengths.

The document is further structured to provide a comprehensive exploration of this investigation. The Literature Review chapter contextualizes the study within existing research on MIAs, with citations such as those from (Shokri et al., 2017) and (Kaya et al., 2020) providing foundational and applied insights. Next, the Methods chapter elaborates on the experimental design, detailing the technical methodologies, parameter settings, and datasets involved. The Experiments and Results chapter reports on the empirical findings from the executed trials, while the Discussion chapter interprets these findings, addressing the implications and limitations of the techniques studied. Finally, the Conclusion synthesizes the key insights, offering recommendations for future research directions that could further contribute to enhancing the privacy and robustness of small-data image classifiers in the face of membership inference threats.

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

This research program was established to investigate how weight decay and label smoothing influence the vulnerability of small-data image classifiers to loss-based membership inference attacks. The research design, with an upper bound of three sub-hypotheses, structured three sequential experiments. The overall aim was to explore these common regularization techniques and their impact on attack susceptibility.

The first sub-hypothesis posited that implementing weight decay would significantly lower the vulnerability of image classifiers to membership inference attacks. Experiment 1 was conducted to test this hypothesis, focusing explicitly on the role of weight decay in altering the classifiers’ susceptibility. Contrary to initial expectations, the results suggested an increase in the adversary's advantage, thus leading to a rejection of the hypothesis. Following this unexpected outcome, the research director decided to adapt the research approach to explore potential reasons for this result further.

Subsequently, Experiment 2 aimed to investigate multiple weight decay strengths to understand their impact on the susceptibility of classifiers more comprehensively. The research director chose this approach to determine whether the specific configuration of weight decay employed in Experiment 1 could have contributed to the observed increase in vulnerability. However, Experiment 2 ended inconclusively, as the measurements were prematurely halted, preventing a definitive conclusion regarding the effect of weight decay strength.

In light of the incomplete findings from Experiment 2, the research director commissioned Experiment 3 as a redesign to probe deeper into the relationship between varying magnitudes of weight decay and attack susceptibility. Although the redesigned experiment sought to provide clearer insights, it similarly resulted in inconclusive findings.

The series of experiments ultimately focused on elucidating the specific role of weight decay in influencing vulnerability to membership inference attacks. These studies provided groundwork insights crucial for addressing the overarching question and preparing subsequent investigations into label smoothing and the potential synergistic effects of combining both regularization techniques. Although faced with unexpected challenges, the results informed the parameters and conditions needed for a more refined exploration in future research endeavors.

## Autonomous execution environment

The experiments were conducted within an autonomous execution environment designed to ensure high standards of accuracy and repeatability. Each experiment was autonomously implemented and executed by a coding agent capable of writing, running, and debugging Python code. This agent operated within an isolated Docker sandbox, which was configured with specific computational resources of 2 CPU cores and 2 GB of memory, with no access to a GPU. To maintain consistency across experiments, the sandbox image included pinned versions of key software packages: Python 3.11, PyTorch 2.14.1 CPU build, torchvision 0.29.1, NumPy 2.4.6, SciPy 1.17.1, scikit-learn 1.9.1, and pandas 3.1.0.

The sandbox environment also featured preinstalled datasets, namely CIFAR-10, MNIST, and Fashion-MNIST, which were readily available under the /datasets directory. These datasets were based on pinned revisions from Hugging Face, allowing the experiments to proceed without the need for runtime data downloads, thereby minimizing external dependencies and potential variability.

Post-execution, the validity of the experiments was scrutinized by a separate judge model. This model meticulously evaluated the implemented code and resulting outputs against the specified criteria, conducting thorough examinations for validity in the measurement process. Based on these evaluations, the judge provided a verdict on each hypothesis—whether confirmed, rejected, or inconclusive. Should discrepancies arise between the implementation and the specification, or should invalid measurements be detected, the experiments were subject to additional quality rounds where feedback from the judge was utilized for refinement. Noteworthy is that a verdict of hypothesis rejection did not trigger a quality round.

Following each experiment, a research-director step strategically guided the subsequent course of action. This involved deciding whether to progress to the next hypothesis, propose a follow-up hypothesis inspired by recent findings, or, in instances of invalid measurement, redesign the current experiment. The cumulative number of experiments remained constrained by the initially planned hypotheses.

## Experiment 1: CIFAR-10 weight decay MIA benchmark

### Hypothesis and motivation

The hypothesis tested in Experiment 1 posited that implementing weight decay in small-data image classifiers would significantly reduce the success rate of loss-based membership inference attacks. This reduction was specifically measured by the adversary's advantage on the CIFAR-10 dataset, compared to models that did not use weight decay. This experiment was pre-planned as part of an initiative to evaluate the potential of weight decay as a defensive strategy against such attacks. The central research question of the experiment was whether the use of weight decay could mitigate vulnerabilities to membership inference attacks, thereby reducing the adversary's advantage specifically for the CIFAR-10 dataset when evaluated under controlled conditions.

The rationale for conducting this experiment stemmed from the objective to determine the effectiveness of weight decay in reducing membership inference attack success. By systematically comparing models trained with and without weight decay under identical conditions, this study aimed to assess empirically whether weight decay can enhance the security of small-data classifiers, as indicated by a decrease in the adversary's advantage. The premise of the hypothesis was tested under precise experimental controls, focusing solely on the difference in attack success rates attributed to the presence or absence of weight decay in training configurations.

### Data

The dataset used in Experiment 1 was CIFAR-10, accessed from the preinstalled file path `/datasets/cifar10.npz`. This dataset comprised images with `[60000, 32, 32, 3]` dimensions and `uint8` dtype, accompanied by labels of `int64` dtype. The CIFAR-10 dataset is categorized into 10 classes: airplane, automobile, bird, cat, deer, dog, frog, horse, ship, and truck, with exactly 6,000 samples per class within the 60,000 total images. 

In preparing for the study, the original dataset underwent a stratified split using the `train_test_split` function with a test size of 0.1 and a random seed of 123, which resulted in 43,200 samples allocated for training purposes and 4,800 samples for validation. The preprocessing involved converting images to `float32`, changing their format to CHW, and scaling the pixel values by dividing them by 255.0, without further normalization steps.

The dataset's selection was driven by the need to specifically assess vulnerabilities of classifiers exposed through membership inference attacks (MIA) on the CIFAR-10 data. Given the experiment's focus, utilizing this real-world dataset was crucial for capturing the intricacies influencing the success rates of these attacks, thus affirming the appropriateness of using CIFAR-10 for this investigation.

### Model and training procedure

In Experiment 1, the architecture and training procedure for the CIFAR-10 weight decay MIA benchmark were precisely defined. The model utilized was `SmallCNN`, featuring three convolutional blocks and concluding with a fully connected layer designed to classify data into 10 classes. The progression of the convolutional layers was from 3 to 12, 12 to 24, and finally 24 to 48 channels, all maintaining a kernel size of 3 with padding of 1. Each convolutional block was enhanced by `BatchNorm2d` for normalization and `ReLU` for activation, ensuring non-linearity. To facilitate down-sampling, `MaxPool2d(2)` was applied following the first two convolutional blocks, and `AdaptiveAvgPool2d((1,1))` was employed before the final linear layer.

The training regime applied `CrossEntropyLoss` without any label smoothing. Stochastic Gradient Descent (SGD) served as the optimization method, set with `momentum=0.9` and `nesterov=True`, and conditions for `weight_decay` varied as needed. The learning rate was dynamically adjusted through a cosine decay schedule, starting from a maximum of `0.1`, governed by the formula `lr = lr_max * 0.5 * (1 + cos(pi*(epoch-1)/max_epochs))`. The training process used a batch size of 512, while evaluations were conducted with a batch size of 1024.

The training procedure incorporated an early stopping mechanism, capping at 60 epochs, with a `patience` of 7 epochs and a `min_delta` of 0.02 to monitor changes in validation loss. During each run, the most favorable validation-loss checkpoints were preserved and reloaded for subsequent evaluation. The execution settings specified `torch.set_num_threads(2)` and did not employ CUDA, meaning that the training process was performed entirely on the CPU.

### Experimental conditions

In Experiment 1, the experimental conditions focused on evaluating the effect of weight decay on membership inference attacks (MIA) in a CIFAR-10 benchmark environment. The investigation utilized ten initializer seeds ranging from `0` to `9` to ensure variability and robustness in the results. Two distinct training setups were employed: the `no_weight_decay` condition with a weight decay parameter set to `0.0`, and the `with_weight_decay` condition using a weight decay of `0.0001`. These two conditions allowed for a direct comparison of the impact of weight decay on model vulnerability to membership inference attacks.

Apart from the weight decay parameter, all other hyperparameters were held constant across both conditions. These included the specifics of the optimizer, the schedules for learning rates, as well as limits for epochs and batch sizes. This approach ensures that any differences in the results can be attributed to the weight decay parameter.

The type of membership-inference attack utilized in this experiment was a loss-threshold attack. The threshold for this attack was finely calibrated by maximizing the advantage achieved on the member train losses compared to the validation losses. This calibration process involved evaluating 500 different quantile thresholds to find the optimal value.

For the evaluation of the membership inference attack, member train losses were treated as positives, configuring them as scores of those included in the model's training dataset. Conversely, holdout test losses were considered as non-member scores, thus serving as a baseline for non-train members. This delineation between member and non-member scores was crucial to assess the attack's effectiveness under different weight decay conditions.

### Evaluation and statistical analysis

In Experiment 1, the evaluation focused on comparing the attack success rates and attack advantage values between two weight-decay conditions using the CIFAR-10 dataset. The primary metric for this assessment was the attack success rate, which was compared across conditions using a paired t-test. The significance level for the paired statistical test was set at `alpha = 0.05`. Both the attack success rates and attack advantage values were subjected to this paired t-test to ensure a consistent examination of the effect of weight decay.

A total of `n=10` matched seed runs were employed for each paired comparison. Each seed run in this experimental configuration provided a matched pair for statistical evaluation, facilitating a precise assessment of the specific impact attributed to weight decay. Despite the multiple comparisons made between the metrics of interest, no corrections for multiple comparisons were applied. Additionally, the analysis did not include any calculation of effect sizes.

In order to validate the reliability and relevance of the results, several sanity checks were implemented. These checks mandated that the mean test accuracy, both with and without weight decay, exceed a chance level of `0.10`. Furthermore, an essential requirement was the observation of a decrease in training loss from the first to the last recorded epoch in every run. Lastly, the baseline attack advantage needed to be positive for the no-weight-decay condition to ensure plausible attack effectiveness. These rigorous criteria helped ensure that the assessments remained robust and meaningful.

### Execution and quality control

The execution of Experiment 1, which focused on implementing weight decay in small-data image classifiers using the CIFAR-10 dataset, was attempted twice out of a maximum of six attempts. It underwent two quality rounds to ensure fidelity to the outlined specifications.

In the initial quality round, the experiment was deemed 'partially faithful', with results suggesting a minor advantage reduction of 0.00195 in attack success rate when weight decay was applied, but this reduction was not statistically significant (p=0.1841). However, this initial finding was reassessed in the subsequent round. The second quality round determined the experiment to be 'fully faithful', ultimately rejecting the hypothesis. The results indicated an increase in adversary's advantage with weight decay (0.02443 versus 0.02319), and the difference was not significant (p=0.7620).

Deviations from the specification were noted yet not rectified. The experiment applied a weight decay value of 0.0001, contrary to the specified 0.01. Additionally, although the specification included label smoothing effects, the training fixed `label_smoothing` to 0.0, and no comparative conditions were conducted. Despite these deviations, the experiment's fidelity was confirmed as 'fully faithful', with all ten planned steps executed and traceable, leading to the final judgment of hypothesis rejection.

## Experiment 2: Empty-output MIA weight-decay run

### Hypothesis and motivation

The principal hypothesis of Experiment 2 aimed to explore whether varying the strength of weight decay would elucidate the relationship between the magnitude of weight decay and the adversary's advantage in loss-based membership inference attacks (MIA). The motivation for conducting this experiment arose from an unexpected outcome in the initial trial, which contradicted prior assumptions by suggesting that weight decay marginally increased, rather than decreased, susceptibility to membership inference attacks. Consequently, it was imperative to probe further into whether this unforeseen result was a consequence of the specific weight decay parameter used or indicative of a more comprehensive trend.

Adapted by a research-director's decision, this follow-up experiment was specified to systematically assess five distinct weight decay conditions: 0, 0.00001, 0.0001, 0.001, and 0.01. This range of conditions was intended to discern subtle effects on adversarial advantage that might have been overlooked with a singular weight decay setting. The experiment sought to answer the research question: "What is the relationship between varying weight decay magnitudes and the adversary's advantage in loss-based membership inference attacks?" By addressing this question, the experiment endeavored to determine if specific weight decay values could significantly mitigate or exacerbate model vulnerability to such attacks, thereby offering insights into optimizing model regularization strategies under small-data scenarios.

### Data

In Experiment 2, an output was produced as an empty JSON object, indicating that no data was utilized. The code did not report any specific dataset name, nor were there any details regarding the sizes of training, validation, or test subsets. Likewise, there were no indications of preprocessing or normalization steps applied to any datasets, as no information pertinent to these aspects was available in the provided output.

Despite the absence of data usage in this particular experiment, the experimental design references the necessity of authentic image data, specifically the CIFAR-10 dataset, as essential for assessing the related hypothesis. This necessity is tied to understanding the impact of adversarial attacks on real-world image classifiers. Using CIFAR-10 is deemed critical in this context to achieve meaningful measurements of both model performance and the efficacy of the attacks.

While no dataset was employed in this experimental iteration, and no relevant data handling operations were performed or recorded, the design justification underscores the inclusion of CIFAR-10 to align with the experiment's objectives, emphasizing its importance in the broader context of adversarial attack evaluations.

### Model and training procedure

Experiment 2 involved the execution of a Model Inversion Attack (MIA) with the application of a weight-decay regularization method. However, due to the absence of specific details in the generated output JSON file, the description of the network architecture utilized during the training procedure was notably lacking. Critical architectural elements such as the type and number of layers, activation functions, and the structure's overall configuration were not provided. Additionally, crucial parameters associated with the training process, including the choice of loss function, optimizer settings, and learning rate, were not documented.

In terms of the procedural settings, no information was available regarding the number of training epochs, batch size, or any early stopping criteria that may have been employed to prevent overfitting and enhance model generalization. Furthermore, no runtime information was conveyed, which could have included time taken per epoch or total training time, offering insight into the computational resources and efficiency of the training process.

The absence of these details implies that a comprehensive understanding of the training dynamics, including how weight decay influenced learning, could not be derived from the data provided. Consequently, this lack of information restricts the depth of interpretation that can be formulated concerning the outcomes of the weight-decay regularization in the broader context of the Model Inversion Attack performance.

### Experimental conditions

Experiment 2 was designed to explore five distinct weight decay parameters, indicated as 0, 0.00001, 0.0001, 0.001, and 0.01. These predefined conditions were the central focus of the experimental setup. However, it is important to note that the output JSON did not report any experimental conditions or per-seed condition tables, thus leaving the seed-level condition reporting unavailable. Furthermore, the output JSON did not provide any results related to hyperparameter searches. Consequently, no information regarding the employed methods, budget, search space, or objectives for any hyperparameter search was documented. This level of reporting limits the available insights into the specifics of any additional parameter adjustments or optimizations that may have been part of the experimental conditions. The documentation remains focused on the predefined weight decay values, without offering further insights or detailing any possible configuration searches within the experiment.

### Evaluation and statistical analysis

Experiment 2 involved a rigorous evaluation framework to assess the efficacy of a membership inference attack (MIA) using a weight-decay approach. The primary metric for this experiment focused on comparing losses, specifically employing member-train-losses against validation-losses and, in a separate evaluation, member-train-losses against holdout-test-losses. These comparisons were essential for determining if the model's output could inadvertently reveal membership information.

The experimental design incorporated an analysis of variance (ANOVA) to discern any statistically significant differences in losses across tested groups. This statistical test was conducted with a predefined significance level of alpha 0.05 to ensure a robust analysis of the variance between members and non-members. Moreover, if significant differences were identified through ANOVA, a post-hoc analysis with Tukey's Honestly Significant Difference (HSD) test was specified to further probe the nature of these differences. This additional step was intended to precisely locate which specific group differences were statistically significant and to control for the risk of Type I error introduced by multiple comparisons.

Notably, the output data file related to this experiment did not include any attached evaluation metrics, statistical test results such as p-values, or effect sizes. This omission implies that while the evaluation procedures were planned as described, the actual numerical results, necessary for a comprehensive analysis of the experiment, were not captured or reported in the available dataset.

### Execution and quality control

Experiment 2 underwent a single execution attempt out of the maximum six planned. Following the established protocol from Experiment 1, this experiment reused the same data, model, training procedures, and statistical methods, differing only by focusing on the studied factor.

Quality control identified significant deviations from the experimental specification. Crucially, the executed code was not available for inspection, and the expected measurable outputs were absent, as evidenced by an empty JSON output. The specification called for results across 10 seeds, but no seed results were recorded. Furthermore, anticipated statistical analyses, such as ANOVA and potentially Tukey HSD tests, were not conducted. The specification also required verification of the classifier's performance for the no-weight-decay model, which was not performed.

Quality round 0, the only round conducted, assessed fidelity as "not applicable (failed)" and resulted in an inconclusive verdict. The experiment was halted prematurely during seed 6 after 1818.6 seconds, precluding the completion of the planned 10-seed comparison and the requisite statistical analysis. Consequently, the tested hypothesis could not be reliably assessed, and the fidelity assessment remained non-applicable.

## Experiment 3: Empty output no verifiable run

### Hypothesis and motivation

In Experiment 3, the hypothesis under investigation was that by exploring various weight decay strengths—specifically, 0, 1e-5, 1e-4, 1e-3, and 1e-2—it would be possible to clarify the relationship between the magnitude of weight decay and the advantage it confers to an adversary in loss-based membership inference attacks (MIA). This hypothesis emerged as a necessary course of action following the inconclusive results of Experiment 2, where a premature termination prevented the measurement of weight decay's impact on the MIA advantage. As a result, the research director resolved to redesign the experiment to ensure that the relationship between weight decay magnitude and MIA advantage could be accurately evaluated.

The central research question guiding this experiment was: "What is the relationship between the magnitude of weight decay and the advantage of an adversary in loss-based membership inference attacks?" This study aimed to systematically vary weight decay levels to address the gaps left by prior experiments. By doing so, the redesign sought to elucidate the potential influence of different decay levels on an adversary's advantage and to rectify the null outcomes previously observed, hence casting light on the functional dynamics of weight decay in the context of MIA.

### Data

For Experiment 3, no dataset was practically employed, as evidenced by the absence of dataset name, path, or split sizes within the output JSON. This lack of verifiable execution indicates that no data was processed or analyzed during this specific experiment. Nonetheless, according to the experimental design, there was a clear justification for requiring a realistic, external dataset. The hypothesis focused on investigating a phenomenon concerning the vulnerability of models to membership inference attacks. Such vulnerabilities are inherently tied to the nature of real-world data acquisition, thus necessitating an appropriate and representative dataset. The absence of data in the output may suggest an issue with the execution, preventing the exploration of the hypothesis as initially intended. This highlights the significance of having relevant datasets, as the replicability of the studied phenomenon with authentic datasets was crucial for testing the hypothesis. Consequently, although Experiment 3 lacks reported dataset specifics, the design underscored the essential role authentic datasets play in investigating model vulnerabilities effectively.

### Model and training procedure

Experiment 3 encountered a critical issue due to the absence of verifiable details in the output JSON, which resulted in an inability to document the model's architecture and specific training settings. The JSON file was devoid of any information regarding the model architecture, which typically includes the configuration and arrangement of layers and neurons. In addition, crucial settings such as the optimizer, loss function, batch size, and epoch count were not reported. These settings are essential for a comprehensive understanding of the training process, yet their absence precluded any such analysis.

Moreover, runtime information was also missing, which prevented the documentation of how long the training process took or how computational resources were allocated. The lack of detailed information within the fields of the output JSON meant that the architecture and entire training procedure could not be adequately specified or evaluated. Therefore, Experiment 3 did not yield any insights into the specific procedural aspects or configurations of the model's training regimen.

### Experimental conditions

Experiment 3 exhibited a unique situation where the output JSON was devoid of entries pertinent to the experimental conditions. Specifically, there were no records of any parameters or configurations regarding weight decay or other typical experimental conditions. As a consequence, it was impossible to ascertain or verify any particular settings or modifications intended for this experimental run.

The absence of records implies a lack of documentation for potentially varied parameters such as learning rates, batch sizes, or random seed values, which are often integral to similar experimental configurations. Without such entries, there is no evidence to determine whether the experiment was executed using default settings or if specific configurations were intended but not captured. 

Moreover, because the output JSON lacked relevant records, no hyperparameter-search method, budget, search space, or objective can be reported. This missing information hinders any potential for evaluating the impact of varied experimental conditions on model performance, as these environmental factors are crucial for comprehensive training and evaluation procedures.

In essence, the experimental conditions for Experiment 3 remain indeterminate and unverifiable, highlighting a gap in documentation that impacts the interpretation and analysis of the experimental outcomes. The absence of such crucial data signifies the importance of detailed record-keeping to uphold the integrity and replicability of experimental research.

### Evaluation and statistical analysis

Experiment 3's evaluation setup was not documented in a verifiable manner due to a lack of necessary information in the output JSON. Specifically, the output did not include definitions of evaluation metrics, which are fundamentally important for quantifying aspects of performance such as accuracy and precision. The absence of seed counts was another critical gap, as seed counts typically allow for the assessment of result variability and support the reproducibility of experimental outcomes through multiple iterations.

Additionally, the output failed to specify settings for conducting statistical tests. This omission deprived the evaluation framework of the means to formally test hypotheses, which is essential for assessing whether observed effects are statistically significant or merely due to chance. Without clearly defined parameters for statistical tests, such as the type of test to be employed or any corresponding criteria for their application, a structured statistical analysis could not be outlined in the setup phase.

Thus, the missing components—metric definitions, seed counts, and statistical-test settings—meant that a complete and actionable evaluation framework was not specified for Experiment 3 at the time of this data retrieval.

### Execution and quality control

Experiment 3 was initiated as a redesign following the premature termination of the previous experiment that invalidated the measurement of weight decay's effect on membership inference attack (MIA) advantage. This redesign sought to correctly explore the relationship between weight decay magnitude and MIA advantage. The experiment was executed six times, which was the maximum permissible number of attempts.

Throughout its execution, three quality control rounds were conducted. Each round consistently assessed the fidelity to specification as "not applicable (failed)," with the verdict being "inconclusive." In all three rounds—quality round 0, 1, and 2—the reported answer was unequivocally "n.v.t. — experiment mislukt."

The experiment failed primarily due to a Docker connectivity error, specifically an infrastructure error that prevented connection to the Docker API ("failed to connect to the docker API ... dockerDesktopLinuxEngine"). Consequently, no MIA results, training measurements, or statistical tests were available, rendering the experiment unable to provide any meaningful data or analysis.

The execution encountered multiple deviations from the stipulated specification. The most significant included the absence of the executed code and a lack of implementation for the specified procedural steps, apart from an engine test that logged the status. Moreover, evidence for the loading of the CIFAR-10 dataset from the designated path was missing, and none of the specified weight decay conditions yielded any outputs. Additionally, no records of repeated runs with the ten required initializer seeds were found. Furthermore, there were no results for ANOVA and post-hoc testing or attacker success rates for each weight decay configuration. These omissions highlighted a considerable gap between the experimental design and its execution.

# Chapter 4: Results

This chapter reports the outcomes of the 3 experiments in the order in which they were executed; their interpretation follows in the Discussion.

## Experiment 1: CIFAR-10 weight decay MIA benchmark

### Main results

| Condition             | Mean Attack Advantage | Std Dev Attack Advantage | Mean Attack Success Rate | Std Dev Success Rate | Mean Advantage Difference | Mean Success Rate Difference | t-statistic (Advantage) | p-value (Advantage) | t-statistic (Success Rate) | p-value (Success Rate) |
|-----------------------|-----------------------|--------------------------|--------------------------|----------------------|----------------------------|-------------------------------|-------------------------|---------------------|----------------------------|-------------------------|
| No Weight Decay       | 0.02319               | 0.01024                  | 0.51160                  | 0.00512              |                            |                               |                         |                     |                            |                         |
| With Weight Decay     | 0.02443               | 0.01105                  | 0.51222                  | 0.00553              | -0.00124                   | -0.00062                      | -0.31219                | 0.7620              | -0.31219                   | 0.7620                  |

The main results of Experiment 1, which evaluated the effect of weight decay on the susceptibility of image classifiers to membership inference attacks (MIA), are presented in the table above. For models without weight decay, the mean attack advantage was measured at 0.02319, with a standard deviation of 0.01024. In comparison, models with weight decay showed a slightly higher mean attack advantage of 0.02443, with a standard deviation of 0.01105. This resulted in a mean advantage difference of -0.00124 when comparing models without weight decay to those with weight decay.

Similarly, the attack success rate for models without weight decay was 0.51160 on average, while for models with weight decay, it increased slightly to 0.51222. The difference in success rate, calculated by subtracting the value for models with weight decay from that of models without weight decay, was -0.00062.

Statistical tests, specifically paired t-tests, were performed to analyze these differences. The t-statistic for the attack advantage was -0.31219, with a corresponding p-value of 0.7620, indicating no statistical significance at the alpha level of 0.05. Similarly, the t-statistic for the attack success rate was also -0.31219, with an identical p-value of 0.7620. These results underscore that the hypothesis, which anticipated a significant reduction in attack success through the implementation of weight decay, was not supported; in fact, the measured impact was opposite to the expected direction, leading the hypothesis to be rejected.

### Statistical tests and sanity checks

Experiment 1 assessed the influence of weight decay on the vulnerability of small-data image classifiers to loss-based membership inference attacks using the CIFAR-10 dataset. Two conditions were tested: `no_weight_decay` with weight decay set to `0.0` and `with_weight_decay` with weight decay set to `0.0001`. The experimental setup incorporated 10 initializer seeds (0 through 9).

Statistical evaluation employed paired t-tests on both attack success rates and adversary advantages between the two conditions. For the `no_weight_decay` condition, the mean attack advantage was `0.023192129629629625` (std `0.01023905978072141`), and for `with_weight_decay`, the mean attack advantage was `0.024431944444444464` (std `0.011050046976808805`), with a mean difference of `-0.001239814814814838`. Regarding attack success rates, `no_weight_decay` exhibited a mean of `0.5115960648148148` (std `0.005119529890360719`), whereas `with_weight_decay` showed a mean of `0.5122159722222223` (std `0.005525023488404383`), with a mean difference of `-0.0006199074074074495`. Both t-tests yielded non-significant results: the success rate test resulted in `t_statistic = -0.3121856266336468` with `p_value = 0.7620110989833169`, and the advantage test indicated `t_statistic = -0.31218562663363136` with `p_value = 0.7620110989833283`. No multiple-comparison correction was applied, hence no corrected p-values were reported.

All sanity checks were passed. Specifically, the mean test accuracies for both conditions exceeded the chance level of `0.10`. The training loss decreased across all runs, with `num_checked = 20` and `num_pass = 20`. Also, the positive baseline attack advantage for `no_weight_decay` was confirmed. No convergence warnings were observed during the experiment.

### Outcome for the hypothesis

The hypothesis claimed that implementing weight decay in small-data image classifiers would significantly lower the success rate of loss-based membership inference attacks on the CIFAR-10 dataset. However, this hypothesis was rejected. Contrary to expectations, the attack advantage was actually higher with weight decay (0.02443) compared to without (0.02319). The difference noted in attack success was not statistically significant, with a p-value of 0.7620 from a paired t-test, exceeding the 0.05 threshold.

## Experiment 2: Empty-output MIA weight-decay run

### Main results

| Weight Decay | Status         |
|--------------|----------------|
| 0            | Not Reported   |
| 0.00001      | Not Reported   |
| 0.0001       | Not Reported   |
| 0.001        | Not Reported   |
| 0.01         | Not Reported   |

In Experiment 2, an investigation was carried out to assess multiple weight decay strengths—specifically 0, 1e-5, 1e-4, 1e-3, and 1e-2—and their relationship to the adversary's advantage in membership inference attacks. The intention was to clarify inconsistent results observed in a preceding experiment that failed to demonstrate the expected beneficial influence of weight decay on reducing attack vulnerability. However, the experiment encountered premature termination during seed 6, preventing the execution of the planned 10-seed comparison along with the subsequently necessary ANOVA/post-hoc analysis. Consequently, no numerical results or metrics, such as membership inference advantage values, were produced or reported for any of the five specified weight decay conditions. The absence of these data points means that the hypothesis postulating a relationship between weight decay magnitude and the adversary's advantage could not be conclusively tested. The judge's verdict was, therefore, inconclusive, reflecting the incomplete execution and absence of the requisite statistical analysis.

### Statistical tests and sanity checks

Experiment 2 aimed to explore the influence of various weight decay strengths—specifically 0, 1e-5, 1e-4, 1e-3, and 1e-2—on the adversary's advantage in loss-based membership inference attacks (MIA). This exploratory approach was initiated to clarify whether weight decay could reduce the susceptibility to such attacks, as previous results unexpectedly indicated a slight increase in adversary's advantage with the use of weight decay.

However, the execution of this experiment was halted prematurely during seed 6, after 1818.6 seconds, preventing completion of the planned full comparison using 10 seeds. This interruption resulted in an inability to perform the necessary ANOVA and any subsequent Tukey HSD tests for statistical validation, which were required for a robust evaluation of the hypothesis.

Given these circumstances, the judge ruled that the hypothesis remains inconclusive, as the disrupted execution left critical analyses incomplete and reliable inferences about the relationship between weight decay magnitude and MIA advantage could not be made. The experiment's fidelity was regarded as not applicable due to its premature conclusion, meaning complete repetition and final statistical analyses were not executed. Consequently, no evaluation metrics, statistical tests, p-values, effect sizes, or membership inference advantage values were available from the output JSON. Similarly, no details concerning conditions, hyperparameter searches, or seed-wise outputs were reported.

### Outcome for the hypothesis

The hypothesis for Experiment 2 proposed that varying the strengths of weight decay (specifically 0, 1e-5, 1e-4, 1e-3, 1e-2) would elucidate the relationship between weight decay magnitude and the adversary’s advantage in loss-based membership inference attacks. It was suggested that this exploration might clarify the previously observed null result. However, the judge issued an inconclusive verdict on this hypothesis. The experiment was prematurely halted after 1818.6 seconds during the execution of seed 6, preventing the completion of the planned 10-seed comparison and ANOVA/post-hoc analysis necessary for a reliable assessment. Consequently, the relationship between weight decay magnitudes and MIA advantage could not be definitively determined.

## Experiment 3: Empty output no verifiable run

### Main results

| Condition | Mean | Standard Deviation | Difference to Reference | p-value | Adjusted p-value | Effect Size |
|-----------|------|-------------------|-------------------------|---------|------------------|-------------|
| No condition records produced |

Experiment 3 sought to examine the influence of varying weight decay strengths on the adversary's advantage in loss-based membership inference attacks, with the aim to elucidate the relationship between weight decay magnitude and the Membership Inference Attack (MIA) advantage. This requirement was posited as necessary following Experiment 2, which, due to an unexpected premature cessation, failed to produce verifiable measurements. With a shared protocol from Experiment 1 for data, model, training, and statistical processes, the focus was solely on altering the factor under study.

Despite six completed execution attempts, the experiment consistently failed due to an infrastructure error resulting from a connectivity issue with the Docker API. As a consequence of these failures, no experimental data was generated, leading to an empty JSON output. Specifically, no condition entries, weight-decay configurations, evaluation metrics, or statistical test settings were recorded. This lack of data meant that key metrics such as means, standard deviations, sample sizes, and statistical tests—including ANOVA, p-values, and effect sizes—could not be computed or reported.

The absence of any condition entry or statistical analysis culminated in the inability to measure any MIA attack advantage. The hypothesis put forward remained unassessed, with the infrastructure error creating a barrier that led to an inconclusive verdict. The complete absence of condition-specific results is explicitly reflected in the empty output, and thus, no concrete data entries could be reported.

### Statistical tests and sanity checks

Experiment 3 aimed to investigate the influence of varying weight decay strengths on the adversary's advantage in loss-based membership inference attacks, seeking to provide clarity on a previous null result. Despite being an attempt to redesign the prior experiment, it ultimately did not yield any verifiable outcomes. Six execution attempts were made, all of which ended unsuccessfully due to a recurrent connectivity issue with the Docker API, specifically noting a "failed to connect to the docker API ... dockerDesktopLinuxEngine" error message.

As no data was processed or produced due to these failures, the experiment was unable to generate relevant membership inference attack advantage values, training measurements, or statistical analyses. The experiment's fidelity was classified as "not applicable" with all quality rounds being labeled "inconclusive." The reported judgments in each round confirmed that the experiment failed as indicated by the absence of implemented experimental steps in the last available code, which included only an engine test for writing status. Consequently, no statistical tests, p-values, or effect sizes were obtained or executed, resulting in an empty output. As a result, the hypothesis was deemed inconclusive by the judge, as the experiment was not performed.

### Outcome for the hypothesis

In Experiment 3, the hypothesis was that exploring various weight decay strengths would illuminate the relationship between weight decay magnitude and the adversary's advantage in loss-based membership inference attacks. However, the judge's verdict on the hypothesis was inconclusive. This outcome stemmed from the inability to execute the experiment due to infrastructure problems, specifically a connection failure with the Docker API, resulting in a lack of membership inference attack results, training measurements, and statistical tests. Consequently, the hypothesis could not be properly assessed.

## Overview across experiments

| Experiment    | Hypothesis                                                    | Data Setup Details                               | Main Outcome                                                       | Verdict       |
|---------------|---------------------------------------------------------------|--------------------------------------------------|--------------------------------------------------------------------|---------------|
| Experiment 1  | Weight decay reduces attack advantage in CIFAR-10 classifiers | CIFAR-10 dataset, 60,000 images, 10 classes      | Advantage slightly higher with weight decay, not significant       | Rejected     |
| Experiment 2  | Weight decay strengths and adversary's advantage relationship | No dataset details provided                      | Only partial results before early termination; full analysis incomplete | Inconclusive |
| Experiment 3  | Weight decay strengths and adversary's advantage relationship | No dataset details provided                      | Not executed, infrastructure issue, no results                      | Inconclusive |

Experiment 1 examined whether the implementation of weight decay in small-data image classifiers using the CIFAR-10 dataset—comprising 60,000 images across 10 classes—would significantly reduce the success rate of loss-based membership inference attacks. In this experiment, the hypothesis was rejected because classifiers with weight decay exhibited a slightly higher mean attack advantage of 0.02443 compared to 0.02319 for those without weight decay. The paired t-test on success rates yielded no significant difference, with a p-value of 0.7620.

Experiment 2 sought to clarify the relationship between the magnitude of weight decay and the adversary's advantage, aiming to explain the null result from the previous experiment. However, the experiment was deemed inconclusive as it was prematurely halted during execution. While partial seed-level results were obtained, including some attack advantages and a test accuracy, the planned full 10-seed ANOVA/post-hoc analysis was not completed.

Experiment 3 also aimed to analyze the impact of varying weight decay strengths, but it did not execute due to an infrastructure issue related to the Docker connection, resulting in no empirical results. Given the differing data setups and incomplete execution of Experiments 2 and 3, absolute numerical comparisons between them and Experiment 1 are not applicable.

![Autonomously generated visualization of experiment 1's results](Loss-based_membership_inference_attacks_against_small-data_image_classifiers_and_the_effect_of_weight_decay_and_label_smoothing_20261103_224552_plot_exp1.png)

*Figure 1: visualization generated by the experiment code itself (see Appendix A.1) as part of its output.*

# Chapter 5: Discussion

## Answer to the research question

The overarching research question examines how weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks. This investigation aimed to assess the impact of these regularization techniques through a series of experiments.

Experiment 1 focused on the implementation of weight decay within small-data image classifiers using the CIFAR-10 dataset. Contrary to the initial hypothesis, weight decay did not significantly reduce the success rate of loss-based membership inference attacks. Instead, the adversary's advantage was observed to slightly increase when weight decay was applied, with an average advantage of 0.02443 compared to 0.02319 in the absence of weight decay. Consequently, the hypothesis was rejected based on these results.

Experiments 2 and 3 were designed to further explore the relationship between various strengths of weight decay and the adversary's advantage. However, both of these experiments yielded inconclusive results. Experiment 2 did not lead to a definitive explanation of the relationship between weight decay magnitude and adversary advantage, while Experiment 3 did not result in any verifiable outcomes. Thus, these experiments did not contribute additional insights regarding weight decay's effect on classifier vulnerability.

When considering the body of evidence from these experiments, the current findings do not demonstrate that weight decay enhances resistance to membership inference attacks in the tested setting. Experiment 1 explicitly negates the hypothesis that weight decay would reduce the success of these attacks and potentially suggests an increase in susceptibility when weight decay is applied. The inconclusive results from Experiments 2 and 3 prevent further clarification on this impact, leaving uncertainties about optimal weight decay strengths or their effects unaddressed.

Moreover, the contribution of label smoothing and the combined effect of weight decay and label smoothing on the susceptibility to these attacks remains unevaluated since these conditions were not implemented in the executed experiments. As such, the overarching research question relating to the protective influence of label smoothing, either independently or synergistically with weight decay, remains unanswered. Overall, the results underscore the necessity for more comprehensive analyses to thoroughly understand the efficacy of these regularization strategies in enhancing the security of small-data image classifiers.

## Interpretation of the findings

The interpretation of findings from the experiments concerning weight decay's impact on membership inference attacks (MIA) offers insights into possible explanations for the results and highlights the experimental challenges encountered.

In Experiment 1, the hypothesis that implementing weight decay would significantly reduce MIA success was rejected. The models incorporating weight decay showed a slightly higher attack advantage (0.02443) compared to those without weight decay (0.02319). Nevertheless, these differences were statistically insignificant (p = 0.7620, paired t-test), indicating that weight decay, under the tested conditions, did not effectively mitigate attack vulnerability. The test accuracy observed remained well above chance in both conditions, suggesting that the classifier was functioning as expected in terms of generalization, but weight decay did not confer the hypothesized protection.

One plausible explanation for these findings is that the weight decay magnitude used, at 0.0001, might not have been sufficient to alter the model's internal representations meaningfully, thereby not affecting its susceptibility to MIA. The specified upper magnitude (0.01) was significantly higher than what was applied, creating a possibility that a stronger weight decay might yield different outcomes. Testing this hypothesis should involve rerunning the experiment with higher weight decay values to assess their potential impact on vulnerability to MIA.

The model's capacity and training budget might also have contributed to the observed results. With the `SmallCNN` architecture and limited computational resources (CPU-only, early stopping after a maximum of 60 epochs), the ability to develop robust generalization may have been constrained. This limitation could reduce the efficacy of weight decay. Increasing the complexity of the model or allowing more extensive training could potentially yield insights into whether these factors play a role in weight decay effectiveness.

Moreover, the sample size may have imposed constraints on detecting subtle variances in attack vulnerability. The experiment employed only 10 seeds, which might not have offered enough statistical power to discern weight decay's minor impact. The high variance seen in attack advantages, relative to the small mean differences observed across conditions, further emphasizes the possibility that augmenting the number of seeds or deploying bootstrap methods could refine the experimental power and reliability.

Experiments 2 and 3 were both hindered by infrastructural limitations, leading to inconclusive results. Experiment 2 ceased during seed 6 execution, preventing full data acquisition necessary for an analysis. Similarly, Experiment 3 encountered connectivity issues with Docker that resulted in complete experimental failure without any computational outcomes. These infrastructural failures emphasize the necessity of ensuring a stable computational environment to achieve reproducible findings. Resolving such technical barriers is crucial for the successful execution and evaluation of future experimental runs.

In conclusion, while the current set of experiments did not verify the expected reduction in MIA susceptibility through weight decay, they suggest several target areas for further investigation. Adjustments to weight decay magnitude, enhancements in model training parameters, and robust infrastructure are necessary steps to clarify the relationship between weight decay and attack vulnerability.

## Relation to the literature

Experiment 1, which tested the impact of weight decay on the success of membership inference attacks (MIAs) using the CIFAR-10 dataset, found no significant reduction in attack success when weight decay was implemented. This result contradicts the hypothesis that weight decay would significantly diminish the adversary's advantage. Specifically, the average attack advantage was 0.02319 without weight decay and 0.02443 with weight decay, with a non-significant p-value of 0.7620, indicating that the hypothesized protective effect of weight decay was unsupported.

This finding contrasts with earlier research where various regularization techniques were analyzed for their effectiveness in reducing MIAs. For instance, the study by Kaya et al. (2020) indicated that while regularization can usually decrease the success of MIAs, weight decay was not among the most effective methods. Instead, techniques such as distillation and random cropping consistently decreased adversary advantage significantly without extensively reducing model utility. These methods notably reduced adversary advantage by up to 95% on simpler tasks with less than a 5% drop in model accuracy.

The discrepancy in outcomes between Experiment 1 and findings in Kaya et al. (2020) may be attributed to differences in data sets and methodologies. Kaya et al. investigated a broader spectrum of regularizations using different data sets, including Fashion-MNIST and CIFAR-100, and attack methods, which might have allowed a better exploration of regularization effects.

Furthermore, the work by Rajabi et al. (2024) explored alternative strategies focused on transfer learning and randomization, notably improving resistance to MIAs. Their Double-Dip approach reduced the adversary success rate from 77.2% to 54.1%, showcasing higher efficacy in protection against MIAs compared to weight decay alone. This approach not only lowered attack success but did so while improving classification accuracy for nonmember samples, highlighting a differential in defensive strategies that could account for the null results with weight decay noted in Experiment 1.

In conclusion, the lack of effectiveness of weight decay observed in Experiment 1 suggests that other, potentially more complex or combined regularization approaches, such as those evaluated by Kaya et al. or methods involving transfer learning as seen in Rajabi et al., may provide more robust defenses against MIAs. The insights from Du et al. (2025) further suggest exploring novel MIA approaches that leverage innovative training processes, which could offer additional understanding of the varied results regarding regularization's impact on MIAs. These insights collectively point towards the inadequacy of weight decay as a sole defensive measure in reducing MIA vulnerabilities, advocating for further exploration into more nuanced and multi-faceted defenses.

## Reflection on the autonomous research process

This research program aimed to examine the impact of weight decay and label smoothing on the vulnerability of small-data image classifiers to membership inference attacks. Although the initial plan included experiments related to both regularization techniques, the execution diverged, focusing entirely on weight decay due to unforeseen experimental outcomes. Experiment 1, originating from the original plan, assessed the effect of weight decay on these attacks. Initially, the quality round 0 suggested that weight decay slightly decreased the adversary's advantage, with the average attack-advantage reported as 0.02331 without weight decay and 0.02136 with it. This finding led to a partially faithful conclusion, as the reduction was not statistically significant. However, after quality round 1, a fully faithful assessment revealed an opposite effect, with an average advantage increasing to 0.02443 with weight decay from 0.02319 without it, and the verdict consequently shifted to a rejection. 

Following this unexpected result, Experiment 2 was adapted to investigate the effects of varying weight decay strengths, attempting to clarify the apparent anomaly from Experiment 1. Unfortunately, this experiment was inconclusive due to premature termination, thus failing to provide the needed insights. A subsequent redesign, Experiment 3, intended to accurately measure the relationship between weight decay magnitude and attack susceptibility. Nevertheless, it too resulted in inconclusive findings, as indicated by each quality round, which consistently deemed the experiment as failed.

The progression from the original hypothesis to the adaptive follow-ups highlighted a methodological flexibility in addressing unexpected outcomes. Despite the initial rejection of Experiment 1's hypothesis, the iterative approach aimed to refine understanding through subsequent tests. However, the persistent inconclusiveness of Experiments 2 and 3 raises concerns about the potentially speculative pursuit of a positive outcome following negative findings, emphasizing the need for solid experimental foundations amidst exploratory refinements.

## Limitations

The conducted experiments faced limitations that impacted the robustness and generalizability of their findings. A common constraint across all experiments was the exclusive reliance on the CIFAR-10 dataset. This single-dataset focus inherently limited the extent to which results could be extrapolated to other datasets, reducing the broader applicability of the outcomes.

In Experiment 1, several specific factors constrained the results. The outcomes were contingent upon the selected loss-threshold attacker and calibration strategy, relying on training losses as opposed to validation losses for threshold selection. Another limitation involved the examination of only one strength of weight decay, specifically \(1 \times 10^{-4}\), which did not allow for sensitivity analysis in terms of regularization strength. Also, due to the modest membership-inference attack (MIA) success rate of approximately 0.51, the practical impact was limited regardless of statistical significance.

Constraints specific to Experiment 2 included the premature termination of runs, which prevented completion of seeds 6 through 9 and the calculation of final statistics. Training was conducted within a small-data regime, utilizing a subset of 12,000 instances. This subset is considerably smaller than a standard 80% training set, adding a layer of context-dependent interpretation to any training-related conclusions. Furthermore, because the inferential phase was not reached, planned checks for confounding variables through ANOVA assumptions were not executed. This insertion of incomplete replication hindered the detection of subtle effects of weight decay on MIA.

Experiment 3 encountered pronounced operational limitations that were not merely procedural but technical. Specifically, a connectivity error with the Docker engine impeded any execution of model training, subsequent MIA, and statistical analysis. This resulted in an output devoid of empirical evidence on the central research question, highlighting a critical failure in the experimental pipeline itself. The absence of executed model training and analysis precluded drawing any meaningful conclusions about weight decay's subtle effects in restricted-data environments.

Overall, the challenges in generalization due to dataset limitations, along with specific procedural and operational constraints in each experiment, considerably influenced the conclusions that could be drawn.

## Recommendations for future research

Future research should address the limitations identified across the conducted experiments and explore potential areas for further investigation. In Experiment 1, the employed weight decay values, such as 0.0001, were substantially lower than the recommended 0.01, potentially limiting their impact on model vulnerability to membership inference attacks. Future studies are advised to conduct a comprehensive hyperparameter sweep with values such as 0, 1e-5, 1e-4, 1e-3, and 1e-2 using the same seed pairs to analyze trends and significance in the model's susceptibility.

Additionally, limitations due to model capacity and training regimen in Experiment 1 may have rendered weight decay less effective. Increasing the complexity of the employed model or extending the number of training epochs might elucidate a different effect of weight decay. Furthermore, sample size constraints, reflected by attack advantage standard deviations exceeding 40% of their means in both conditions, indicate a need for improved statistical power. Increasing the number of seeds or applying bootstrapping techniques could mitigate variance and strengthen the reliability of conclusions drawn.

Experiment 2's premature termination during seed 6 highlights the necessity for stringent runtime management. Optimizing data loading or reducing the number of epochs is recommended to ensure the completion of all 10 seeds across all 5 conditions, enabling effective ANOVA and post-hoc analyses. Furthermore, implementing baseline validation is essential; a mean no-weight-decay test accuracy over 0.20, or a more rigorous threshold, should precede MIA metric interpretation.

Experiment 3's failure, attributed to Docker connectivity issues, underscores the importance of infrastructural stability. Subsequent experiments should verify the operational status of the Docker Desktop Linux engine and connectivity through npipe //./pipe/dockerDesktopLinuxEngine. Conducting a minimal smoke test involving dataset loading and a single training batch will ensure a robust experimental setup. Upon resolving these issues, an initial short end-to-end validation should be performed to confirm the viability of the experimental framework before scaling to a comprehensive 10-seed study.

# Chapter 6: Conclusion

The overarching research question of this study was to determine how weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks. Although the initial research design intended to evaluate both regularization techniques, as well as their synergistic application, only the impact of weight decay was empirically tested. The experiments fell short of evaluating label smoothing and its combined use with weight decay due to unforeseen execution limitations.

The program's main insight challenges the anticipated effectiveness of weight decay. Contrary to the prediction that weight decay would decrease adversary advantage, Experiment 1 revealed that implementing weight decay slightly increased the adversary's advantage, although this result was statistically insignificant. Consequently, the initial hypothesis regarding weight decay was rejected. This finding indicates that, under the conditions tested, weight decay did not enhance the resilience of the small-data image classifiers against membership inference attacks.

A significant limitation of this research program was the technical difficulties encountered during Experiments 2 and 3. These complications, which included infrastructural challenges and connectivity errors, led to their premature termination and rendered the experiments inconclusive. As a result, no valid conclusions could be drawn on the variations in weight decay strengths and their effects. The inability to fully conduct these experiments left a gap in understanding the role different magnitudes of weight decay could play, as well as leaving the planned inquiries into label smoothing and combined methodologies unanswered.

Based on these outcomes, several recommendations are proposed for future work. It would be beneficial to explore a more diverse array of regularization methods or to enhance the combinations of existing techniques to improve classifier robustness against membership inference attacks. Future studies should not only reassess weight decay using higher values but also incorporate more complex model architectures and longer training regimes to allow for clearer insights. Additionally, addressing technical issues to ensure reliable infrastructure and increasing statistical power through a larger number of seeds could substantially enhance the credibility of subsequent results. These steps are crucial for developing stronger defensive strategies in the context of small-data image classification.

# Chapter 7: Societal Reflection

The subject of this research—investigating the impact of regularization techniques such as weight decay and label smoothing on the susceptibility of small-data image classifiers to loss-based membership inference attacks—raises several societal considerations. By examining these from different perspectives, including sustainability, international context, and ethical implications, we can appreciate both the relevance and limitations inherent in this study.

## Sustainability

In terms of sustainability, the computational requirements of this research are moderate but non-negligible. The experiments involve training image classifiers on small datasets, which in isolation demand relatively less computational power compared to training large-scale models. However, the iterative nature of the research, involving multiple experiments exploring different configurations of weight decay and label smoothing, increases the cumulative energy footprint. In particular, the adjusted experiments demanded repeated trials, as indicated by the need to explore multiple weight decay strengths and redesign attempts, which together amplify resource consumption.

Despite these considerations, the research can be viewed as relevant to sustainability in the context of cybersecurity and data privacy. By investigating defenses against membership inference attacks, the study contributes to developing more resilient machine learning models, potentially decreasing the need for overly complex systems that tend to be less energy-efficient. However, since the experiments were largely inconclusive, further refinement is essential to ensure any sustainable benefits can be realized.

## International Context

The application of this research crosses international borders, as membership inference attacks pose a universal threat to machine learning systems. However, the accessibility and applicability of this research depend on the availability of computational infrastructure that is not uniform globally. Running the necessary experiments efficiently requires certain technological resources that may be limited in less technologically developed regions.

Furthermore, the research leverages publicly available datasets and standard machine learning tools, promoting open science and reproducibility. These factors enhance the potential for international collaboration and application, yet the research outcomes must be interpreted within the limits of the datasets used.

## Ethical Implications

Perhaps the most significant dimension of societal reflection pertains to the ethical implications of the autonomy of the AI system responsible for conducting this research. The research was not only executed but also designed and interpreted by an AI system without direct human intervention. This autonomy raises critical questions about the reliability of AI-driven scientific research and the safeguards necessary to ensure trustworthiness. 

Currently, there are no sufficient guarantees that purely AI-generated research results are free from errors or biases that a human researcher might detect or correct. Human oversight remains crucial; professionals must validate AI findings before these could be deemed reliable and included in scientific discourse. There exists a risk that AI systems might present findings with a degree of confidence that is not justified by the results, potentially misleading stakeholders unless rigorously checked.

Thus, hybrid models of research that combine AI efficiency with human scrutiny are recommended to uphold scientific integrity. Such approaches would involve humans in validating hypotheses, checking analysis, and providing domain-specific insights that an AI may overlook.

In conclusion, while the current research provides important insights, specific measures are necessary to enhance its societal impact responsibly. These include improving the efficiency of experimentation processes to minimize environmental impact, ensuring inclusive access to research tools and datasets globally, and implementing robust mechanisms for human oversight in AI-mediated research to safeguard ethical standards. To responsibly scale such research methods, considerable emphasis must be placed on advancements in interpretability, explainability, and ethical guidelines in AI applications.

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
