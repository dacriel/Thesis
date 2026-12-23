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

The rise of machine learning models in various fields has highlighted privacy risks, notably through membership inference attacks (MIAs) that can determine whether a data sample was in a model’s training set. This is particularly concerning for small-data image classifiers vulnerable to overfitting. This study examines the impact of regularization techniques, specifically weight decay and label smoothing, on the susceptibility of such classifiers to loss-based MIAs. Conducted autonomously by an AI system, the research involved a series of experiments using the CIFAR-10 dataset. The first experiment established a baseline, revealing that weight decay slightly increased MIA success rates, contrary to expectations. Subsequent experiments, aimed at exploring different magnitudes of weight decay, were hindered by technical difficulties, leaving the question of label smoothing unexplored. The findings suggest that weight decay does not inherently enhance model privacy in small-data contexts, emphasizing the need for comprehensive defensive strategies. Future work should expand the scope by integrating label smoothing and addressing technical execution resilience, aiming to develop more robust privacy-preserving measures in machine learning.

**Keywords:** Membership inference attacks, Small-data image classifiers, Weight decay, Label smoothing, Model privacy.

# Extended Abstract

## 1. Introduction

The rise of machine learning models in various fields has heightened concerns over data privacy, particularly due to their vulnerability to membership inference attacks (MIAs). These attacks expose if a sample was part of the training dataset, posing significant privacy risks, especially for small-data image classifiers susceptible to overfitting. This study investigates the impact of regularization techniques, specifically weight decay and label smoothing, on the vulnerability of such classifiers to MIAs. Although regularization is suggested to protect against these attacks, its effectiveness is debated. Addressing this is crucial, given the privacy stakes in sectors like healthcare and finance.

An AI research system autonomously conducted this exploration, from hypothesis formulation to experimentation and analysis. The core research question is: "How do weight decay and label smoothing affect small-data image classifiers' susceptibility to loss-based MIAs?" We delve into this through three hypotheses: establishing a baseline with weight decay, examining various weight decay levels, and refining these findings to better understand their impact on vulnerability.

## 2. Methodology

The study consists of three interconnected experiments, each autonomously designed and executed by an AI system, with outcomes guiding subsequent steps. Experiment 1 establishes a baseline by comparing MIA success rates in models with and without weight decay using CIFAR-10 and small CNN models. Experiment 2 examines the influence of different weight decay strengths but faces incomplete data collection due to technical issues. Experiment 3 attempts to rectify these issues but encounters infrastructural failures.

### Experiment 1: Weight Decay Baseline

We hypothesized that weight decay would reduce MIA success rates. Using CIFAR-10 with models trained to convergence, the experiment compares performance between models with and without weight decay. Attack success rates and adversary advantages are analyzed using paired t-tests across ten initializations.

### Experiment 2 and 3: Exploring Weight Decay Strengths

Experiment 2 sought to clarify the relationship between weight decay magnitude and adversary advantage, using multiple configurations (0, 1e-5, 1e-4, 1e-3, 1e-2), but was prematurely halted. Experiment 3 aimed to troubleshoot prior issues but was thwarted by Docker connectivity problems.

## 3. Results

### Results of Experiment 1

Contrary to expectations, weight decay slightly increased the success rate of MIAs. Models without weight decay showed a mean attack advantage of 0.02319, while those with it had 0.02443. The paired t-test revealed no significant difference (t = -0.3122, p = 0.7620). Classification accuracy averaged above chance level for both models.

### Results of Experiment 2 and 3

Experiment 2's exploration of weight decay's varying levels was incomplete due to technical interruptions. Experiment 3's attempt to rectify these issues was unsuccessful due to infrastructural failures, leaving these hypotheses unvalidated.

## 4. Discussion and Conclusion

This research underscores the challenges of using weight decay as a defense against MIAs in small-data scenarios. Contrary to some prior studies, weight decay at tested magnitudes did not decrease MIA success rates. Technical failures curtailed an exhaustive assessment of weight decay strengths and label smoothing, limiting the study's capacity to fully address the research question.

Current literature describes mixed results for regularization effectiveness. While Kaya et al. (2020) noted potential privacy benefits, our findings prompt caution. The need for complementary defenses, such as adversarial training or data augmentation, becomes evident given weight decay's limited standalone efficacy.

Future research should extend the range of regularization strengths and explore label smoothing in varied model settings. Comprehensive hyperparameter analyses, across wider datasets, will further clarify regularization's role in AI privacy strategies. Despite setbacks, this study lays groundwork for adaptive privacy protections in the face of evolving MIAs.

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
- **DtC** — Distance-to-Confidence
- **CIFAR-10** — Canadian Institute For Advanced Research 10
- **CNN** — Convolutional Neural Network
- **AUC** — Area Under the Curve
- **TPR** — True Positive Rate
- **FPR** — False Positive Rate
- **TRAJECTORYMIA** — Trajectory-based Membership Inference Attack
- **IMIA** — Imitative Membership Inference Attack
- **ASR** — Adversary's Success Rate
- **TL** — Transfer Learning

# Chapter 1: Introduction

The increasing deployment of machine learning models in diverse applications has brought to light significant privacy concerns, particularly through membership inference attacks (MIAs). These attacks exploit a model's ability to potentially reveal whether a specific sample was part of the training dataset. The risk is notably acute for small-data image classifiers, which are more prone to overfitting—a condition that enhances their susceptibility to such attacks. This research investigates the impact of regularization techniques, specifically weight decay and label smoothing, on the vulnerability of small-data image classifiers to loss-based MIAs. Regularization has been proposed as a mechanism to mitigate these vulnerabilities, yet its effectiveness remains contested, with studies suggesting both potential benefits and pitfalls. Given the privacy implications in sensitive domains such as healthcare and finance, exploring these strategies is crucial for understanding how to better safeguard machine learning models.

This research was conducted autonomously by an AI research system, from hypothesis generation to experimentation and result interpretation, free from human intervention. Detailed methodologies are presented in the Methods section.

The overarching research question guiding this study is: "How do weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks?" To thoroughly address this question, three complementary hypotheses are explored. The first hypothesis establishes a baseline by integrating weight decay into small-data image classifiers to examine its effect on reducing MIA success rates. The second hypothesis refines the investigation by experimenting with various strengths of weight decay to better understand the relationship between its magnitude and the adversary's advantage in MIAs. The third hypothesis builds upon the previous findings by redesigning experiments to address any observed issues, further elucidating the impact of weight decay on vulnerability. Together, these hypotheses form a comprehensive approach to determine whether these regularization techniques can serve as effective defenses against membership inference threats.

The remainder of this document is structured as follows. The subsequent sections detail the methodologies employed, outlining how each experiment was conducted by the AI system. This includes descriptions of the datasets used, the model configurations, and the assessment metrics for verifying each hypothesis. Thereafter, results from these experiments are presented and analyzed to evaluate the effectiveness of each regularization technique. The document concludes with a discussion of the findings, their implications for improving model privacy, and suggestions for future research paths to address remaining challenges and opportunities in this domain.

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

This research investigates the effects of weight decay and label smoothing on the vulnerability of small-data image classifiers to loss-based membership inference attacks (MIA). The methodological approach consists of a series of interconnected experiments, each autonomously designed and executed by an AI research system. These experiments aim to address the overarching research question by exploring three distinct hypotheses in sequence. The initial hypothesis establishes a baseline effect of weight decay, the second investigates the effects of various weight decay strengths, and the third, a redesign of the second, aims to account for prior null results by further refining the analysis of weight decay strength. Conducted adaptively, each experiment’s outcome determined the subsequent step, allowing either progression to further exploration, hypothesis adaptation based on unexpected findings, or redesigns following invalid measurements.

## Experiment 1: Weight Decay Baseline

**Hypothesis:** Weight decay in small-data image classifiers will significantly reduce the success rate of loss-based MIAs compared to models without weight decay.

**Research Design/Type:** Comparative Benchmarking

**Data (Dataset Justification):** The CIFAR-10 dataset was used for its relevance to the vulnerabilities being tested in image classifiers. The use of a real-world dataset is essential to capture the nuances affecting attack success rates.

**Experimental Setup:** The experiment implemented a small Convolutional Neural Network (CNN) on CIFAR-10, comparing performance with and without weight decay. Each model was trained to convergence using early stopping, and an attacker evaluated MIA success based on loss values. A baseline advantage was gauged without weight decay, followed by testing weight-decayed models. Paired t-tests assessed the significance of differences in attack success rates, a metric based on adversary advantage across ten initializer seeds.

**Results:** The hypothesis was rejected as weight decay slightly increased the success rate of attacks, with no significant difference found (t = -0.3122, p = 0.7620). This unexpected result prompted an adaptation in the next experimental hypothesis, focusing on various weight decay levels.

## Experiment 2: Exploring Weight Decay Strengths

**Hypothesis:** Multiple weight decay strengths would clarify the relationship between weight decay magnitude and adversary’s advantage in MIAs, explaining the earlier null result.

**Research Design/Type:** Empirical evaluation of weight decay variations on MIA vulnerability.

**Data (Dataset Justification):** As with experiment 1, CIFAR-10 was deemed essential for a meaningful measurement of model performance and attack efficacy.

**Experimental Setup:** This experiment extended the first by introducing five distinct weight decay configurations (0, 1e-5, 1e-4, 1e-3, 1e-2), training models with each configuration. The process included a comprehensive approach to evaluating attacker success using loss values. It also planned an ANOVA to discern statistical differences across configurations, with post-hoc tests if needed.

**Outcome:** Unfortunately, the experiment was unsuccessful due to premature termination during execution, obstructing the completion of required statistical analyses. As a result, a redesign was necessary to produce valid results.

## Experiment 3: Redesigned Multiple Weight Decay Experiment

**Hypothesis:** The same as Experiment 2, this attempt sought to mitigate prior issues by limiting runtime and optimizing execution conditions.

**Research Design/Type:** Similar empirical evaluation, redesigned following invalidation.

**Data (Dataset Justification):** Consistent dataset choice, CIFAR-10, due to its pertinence in real-world model evaluations.

**Experimental Setup:** The setup intended to further explore varied weight decay strengths and included a detailed strategy to rectify prior premature stops, such as optimized data loading and stepwise logging for runtime efficiency.

**Outcome:** This final experimental attempt failed due to a technical infrastructure problem related to Docker connectivity, preventing execution of the redesigned experiment and collection of insightful results.

### Conclusion on Autonomous Execution

All experiments were autonomously designed and executed by the AI research system, which operated within a sandbox environment to ensure safe implementation. The system attempted automatic error recovery; however, issues such as infrastructure connectivity (Docker API failures) limited its ability to resolve certain failures. The adaptively guided sequence of experiments successfully demonstrated autonomous iterative refinement, albeit not all intended insights were gathered due to infrastructural constraints and unforeseen computational terminations. Future steps include refining runtime environmental setups and more robust infrastructural checks to enhance resilience against such operational obstacles.

# Chapter 4: Results

## Results of Experiment 1

In Experiment 1, the research examined the effect of weight decay on the success rate of loss-based membership inference attacks against small-data image classifiers using the CIFAR-10 dataset. The weight decay was set at 0.0001, and comparisons were made between models trained with this weight decay and those without.

For the attack advantage metric, the analysis reported a mean advantage of 0.02319 (standard deviation 0.01024, n=10) for models without weight decay. In contrast, models with weight decay showed a mean advantage of 0.02443 (standard deviation 0.01105, n=10). The mean difference between these conditions (no weight decay minus with weight decay) was -0.00124, indicating a slight increase in attack advantage with weight decay.

Regarding the attack success rate, models without weight decay had a mean success rate of 0.51160, while those with weight decay registered a mean success rate of 0.51222. The comparison yielded a mean difference of -0.00062. A paired t-test on the attack success rates resulted in a t-statistic of -0.3122 and a p-value of 0.7620, which is not statistically significant at an alpha level of 0.05.

Additionally, the classification accuracy of the models was assessed. The test accuracy for models without weight decay averaged 0.65147, while models with weight decay averaged 0.62917, both significantly above the chance level of 0.10.

## Results of Experiment 2

Experiment 2 was designed to explore the relationship between varying magnitudes of weight decay and the adversary's advantage. However, the experiment was halted prematurely due to a technical issue, which resulted in incomplete data collection. Only some of the weight decay conditions (0, 1e-5, 1e-4, 1e-3, 1e-2) were assessed across different seeds, with seeds 0 to 5 being evaluated before the interruption during seed 6. Consequently, the inter-seed variations and full ANOVA analysis could not be completed.

## Results of Experiment 3

Experiment 3 aimed to reconduct Experiment 2 with improved execution by reducing runtime per experiment. Unfortunately, this attempt encountered infrastructural issues related to Docker connectivity ("failed to connect to the docker API"), preventing any meaningful experimental data from being collected or analyzed. Given these setbacks, there were no evaluable outcomes for adversary advantage or attack success rates.

## Comparative Analysis

While Experiment 1 established a baseline comparison for models trained with and without weight decay, it reported unexpected results where weight decay slightly increased the adversary's advantage rather than reducing it. Any comparative analysis with Experiments 2 and 3 remains incomplete due to their unsuccessful execution. Therefore, the results primarily reflect an initial examination of weight decay effects in small-data regimes without further extension into varying decay magnitudes.

![Autonomously generated visualization of experiment 1's results](Loss-based_membership_inference_attacks_against_small-data_image_classifiers_and_the_effect_of_weight_decay_and_label_smoothing_20261209_185710_plot_exp1.png)

*Figure 1: visualization generated by the experiment code itself (see Appendix A.1) as part of its output.*

# Chapter 5: Discussion

The goal of this research program was to evaluate the impact of weight decay and label smoothing on the susceptibility of small-data image classifiers to loss-based membership inference attacks (MIAs). Despite the structured sequence of experiments and methodological rigor, challenges in obtaining conclusive results were evident. This discussion synthesizes the findings from the conducted experiments, connecting them to existing literature, addressing limitations, and proposing future research directions.

## Answering the Overarching Research Question

The three experiments were intended to incrementally explore the influence of weight decay and ultimately label smoothing on MIA vulnerability. Experiment 1 aimed to establish a baseline by testing a single weight decay setting, which surprisingly indicated that weight decay slightly increased rather than decreased MIA susceptibility. Subsequently, Experiment 2 was designed to explore multiple weight decay strengths to explain the null result from Experiment 1. However, the experiment faced procedural challenges and was aborted early, rendering its findings inconclusive. Similarly, Experiment 3, a redesigned version of Experiment 2, encountered technical failures preventing execution. Thus, the overarching research question could not be fully addressed due to a lack of conclusive evidence: weight decay did not demonstrate a reduction in MIA susceptibility, and label smoothing could not be evaluated, given the absence of related experimental data.

## Integration with Literature

The results from Experiment 1, where weight decay did not reduce MIA success rates, stand in contrast with prior studies suggesting some defensive benefits of regularization. Kaya et al. (2020) reported a general reduction in adversary advantage with regularization, including weight decay, though they cautioned against a "false sense of privacy." This discrepancy underscores the varied effectiveness of weight decay dependent on contextual factors such as dataset and model architecture. Unlike weight decay, techniques identified in the literature, such as distillation and random cropping, exhibited clearer adversarial reduction (Kaya et al., 2020), suggesting the need for complementary strategies.

The literature on MIAs, highlighted by Shokri et al. (2017), introduces foundational attack methodology while subsequent studies (e.g., Liu et al., 2022) propose trajectory-based approaches. These advances imply that standard regularization alone may be inadequate in providing robust defenses. Moreover, innovative methods such as LeakBoost (Taub et al., 2026) illustrate advancements in exploiting model vulnerabilities, further emphasizing the insufficiency of basic regularization for comprehensive protection.

Collectively, these studies highlight the challenges of securing models in small-data settings, where techniques such as weight decay provide only limited benefits. In particular, weight decay's effectiveness may be contextually bound and require synergistic application with other methods to approach the efficacy seen with methods like differential privacy.

## Limitations

The limitations of this research are multifaceted. Firstly, the experiments were constrained to CIFAR-10, one simple CNN architecture, and a narrow scope of weight decay settings, limiting the broader applicability of the findings. Within Experiment 1, the single weight decay factor (1e-4) may not have been representative, as the adaptability across strengths was unexplored due to subsequent experiment abortive results. The small effect sizes on MIA (success rates approximating 0.51) additionally weaken practical implications regardless of statistical significance.

Experiments 2 and 3 faced procedural and infrastructural breakdowns, impeding completion and data collection, thereby curtailing any inference on weight decay's specific impact across varying magnitudes. The absence of a successful measure means potential distinguishing capabilities between training and non-training samples likely remain unexplored. Misalignment with the research question, a desire for generalizable solutions on small data, remains, given the methodological shortfalls.

## Recommendations for Future Research

Future research should prioritize exploring the nuanced effects of weight decay using comprehensive hyperparameter sweeps across a diversified set of architectures and datasets. Additionally, incorporating label smoothing, as initially intended, can provide a more holistic view of regularization strategies against MIAs. Future experiments should implement robust runtime management and logging to avoid premature terminations and secure data. Given the promising insights from prior literature, examining hybrid solutions, incorporating advanced techniques like transfer learning with randomization (Rajabi et al., 2024), or trajectories-based inferences (Liu et al., 2022) could enrich the defensive arsenal against MIAs. Reporting detailed effect sizes and confidence intervals alongside p-values is also advisable to convey practical implications beyond statistical significance.

Overall, while this research set a foundational pathway, considerable work remains to realize adaptive, privacy-preserving AI systems in small-data contexts. The pursuit of adaptive privacy measures calls for interdisciplinary efforts across machine learning, security, and applied cryptography, with an emphasis on scalability and real-world applicability.

# Chapter 6: Conclusion

The overarching research question addressed in this program was: How do weight decay and label smoothing affect the susceptibility of small-data image classifiers to loss-based membership inference attacks (MIA)? Across our series of experiments, we sought to determine the impact of weight decay under varying conditions on the adversary's advantage in these attacks. Despite the limited success in empirically validating the intended hypotheses, our findings indicated that weight decay, at the tested magnitude, did not reduce the advantage of such attacks. The initial hypothesis, which posited a reduction in MIA success rates with weight decay, was rejected as the results unexpectedly showed a slight increase, though not statistically significant.

The primary contribution of this research is the insight that weight decay, a common regularization method, may not inherently reduce MIA vulnerability in small-data scenarios, challenging assumptions about its effectiveness in model security contexts.

The study's main limitations include the experiment's confinement to a single dataset (CIFAR-10), potential sensitivity to the regularization strength which was not fully explored due to technical setbacks, and infrastructural issues that led to incomplete experiments. Additionally, practical significance was limited by the small effect sizes observed.

Looking forward, future research should incorporate a comprehensive hyperparameter sweep of weight decay strengths and integrate label smoothing, offering a broader view of regularization techniques on MIA susceptibility. Conducting experiments across diverse architectures and datasets could shed light on domain-dependent vulnerabilities. Ensuring robust infrastructural support to avoid technical failures and adopting rigorous statistical analyses, such as incremental ANOVAs, will enhance the reliability of outcomes.

# Chapter 7: Societal Reflection

The exploration of loss-based membership inference attacks on small-data image classifiers is a pertinent area of research that intersects with multiple societal dimensions, including sustainability, international applicability, and ethical considerations. This study specifically investigates how regularization techniques like weight decay and label smoothing can potentially mitigate the susceptibility of such classifiers to these attacks. Given the autonomous nature of the research design and implementation, there is a further ethical layer concerning the reliability and accountability of AI-driven science.

## Sustainability

The sustainability implications of this research are twofold. Firstly, the energy consumption associated with executing multiple image classification experiments is non-negligible. The deployment of numerous seeds and varying strengths of weight decay in experiments 2 and 3 required considerable computational resources. Each run demands the deployment of models across numerous iterations, which, despite using modest-sized datasets like CIFAR-10, compounds to a significant energy footprint especially when experiments face repeated infrastructure failures or require redesigns.

Secondly, from the perspective of the research topic, this work does not inherently contribute to energy-efficient advancements. Rather than proposing more computationally efficient algorithms, the focus is on understanding the vulnerabilities of existing models—a critical yet indirect contribution to sustainability. Addressing these vulnerabilities can lead to secure systems that may potentially prevent misuse of resources but do not directly mitigate the computational demands of training classifiers.

## International Context

The universality of methods employed in this research is potentially limited by the varying availability of computing resources and necessary datasets across different regions. Small-data classifiers, while conceptually straightforward, necessitate access to image datasets like CIFAR-10, which must be available and relevant in diverse locales. Furthermore, infrastructure constraints affecting reproducibility were evident in the runtime failures and Docker-engine issues encountered in experiment 3.

Open science practices could play a crucial role in addressing these challenges by sharing results, methodologies, and datasets openly. However, this research's reliance on proprietary tools such as specific Docker setups indicates a gap. Ensuring that models and infrastructure are accessible and validated across different contexts is crucial for the broader applicability of these findings.

## Ethical Implications

The most profound ethical implications of this research lie in its governance by an AI system. Conducted autonomously from design to execution, this study raises significant questions about the reliability and validation of AI-generated scientific work. While AI offers the promise of enhanced efficiency and untapped insights, the autonomy exercised here presents challenges regarding oversight and accountability.

Readers of AI-generated research do not have traditional guarantees of reliability—the same level of scrutiny and error checking by human experts is lacking. The results, particularly non-conclusive and infrastructure-failed phases such as experiment 3, highlight AI’s limitations. It is integral that human experts remain involved in the validation process to ensure that findings are robust and accurately reported.

Furthermore, there is a risk that an AI system might present findings with undue confidence, potentially misleading stakeholders if not validated by human oversight. It is crucial to strike a balance between leveraging AI capabilities and maintaining rigorous scientific standards through human intervention and verification.

## Suggestions for Improvement

To responsibly advance this research area, several measures could be implemented:

1. **Enhanced Energy Efficiency**: Incorporating techniques that reduce computational demands, such as model pruning or efficient hyperparameter tuning, could lower the overall energy footprint.
   
2. **Broader Infrastructure Compatibility**: Ensuring that methodologies are independent of specific, potentially inaccessible infrastructures would aid reproducibility and international applicability.

3. **Human-AI Collaboration**: Establishing a framework for human oversight that integrates the benefits of AI’s analytical power with the critical reasoning of human experts is essential. This could include pre-publishing human validation of AI-generated findings and transparent reporting of the AI's role in research processes.

4. **Expanded Open Science Practices**: Sharing more than just datasets—extending to infrastructure configurations and AI pipelines—would augment international collaboration and reproducibility.

Implementing these suggestions could not only enhance the robustness and relevance of this research but also set a standard for responsible AI use in the scientific domain.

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
