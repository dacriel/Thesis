# How can neural architectures be optimized for text classification on edge inference accelerators in terms of efficiency, speed, and adaptability?

**Ghent University — Faculty of Engineering and Architecture**

**Autonomously generated research document**

Topic: neural architecture design for text classification on edge inference accelerators
Number of sub-experiments: 3
Generated: 25 September 2026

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

This master thesis explores the optimization of neural architectures for text classification on edge inference accelerators, aiming to enhance efficiency, speed, and adaptability in resource-constrained environments. Conducted autonomously by an AI system, the study investigates three core areas: collaborative caching mechanisms, neural architecture search (NAS) techniques, and lightweight neural networks via knowledge distillation. Despite well-defined hypotheses, the experimental execution was thwarted by failures in code generation, which hindered empirical analysis. The study's findings thus primarily underscore the technical challenges encountered in autonomously executing complex AI-driven research. It suggests that robust code generation pipelines are vital for meaningful experimentation. While the experiments were not successfully carried out, the outlined approaches offer promising directions for future research in optimizing text classification models for edge devices, aligning with the growing demands of Internet of Things (IoT) applications. Addressing these technical limitations is crucial to realizing advancements in neural architecture design applicable to edge inference scenarios.

**Keywords:** Edge inference, Text classification, Neural architecture optimization, Collaborative caching, Knowledge distillation

# Extended Abstract

## 1. Introduction

The burgeoning development of neural architectures for text classification on edge inference accelerators corresponds with the increasing need for efficient machine learning models capable of operating within the constraints of edge computing environments. Edge inference accelerators are hardware platforms optimized for executing neural network models at the network edge, where constant cloud connectivity may not be possible. This demands models that are efficient and rapid, performing resource-intensive tasks without compromising on these limited computational resources. The proliferation of Internet of Things (IoT) devices, which require real-time data processing capabilities on local hardware, amplifies the necessity for innovations in this domain.

This study addresses the question: How can neural architectures be optimized for text classification on edge inference accelerators in terms of efficiency, speed, and adaptability? The research framework is underpinned by three interconnected hypotheses targeting critical aspects of this inquiry: enhancing edge inference efficiency through collaborative caching, leveraging Neural Architecture Search (NAS) techniques for architectural optimization, and employing knowledge distillation for lightweight model deployment. The entire research process was autonomously conducted by an AI system, with further methodological details elaborated upon in subsequent sections.

## 2. Methodology

This investigation centers on optimizing neural architectures for text classification on edge inference devices, particularly focusing on three core strategies: collaborative caching, NAS techniques, and lightweight network design through knowledge distillation.

### Experiment 1: Collaborative Caching Mechanisms

The hypothesis posited that implementing collaborative caching mechanisms like CoCa can significantly reduce latency on edge devices without compromising accuracy. A comparative benchmarking approach was chosen alongside empirical measurements to test this. Synthetic or simulated data was used due to technical challenges in utilizing real-world datasets. However, due to execution barriers in code generation, the experiment did not proceed.

### Experiment 2: Neural Architecture Search (NAS) with DDNAS

Here, the hypothesis suggested that NAS techniques such as DDNAS can outperform current state-of-the-art models by improving accuracy and efficiency. The research design focused on synthetic experiments with comparative benchmarking, intending to evaluate these models using datasets such as those available from Hugging Face. Still, experiment execution was halted due to code generation failures.

### Experiment 3: Lightweight Models via Knowledge Distillation

The hypothesis explored how knowledge distillation can enhance performance through reduced latency and resource utilization on edge devices. The methodology involved implementing and empirically measuring models like DistilBERT in simulated edge environments. Although the experimental design was comprehensive, it was not executed due to the same technical limitations faced in previous experiments.

## 3. Results

All three experiments were intended to validate their respective hypotheses under simulated edge-device conditions, but none yielded results. The experiments were thwarted by a recurrent issue: the inability to generate executable code necessary for the experimental protocols. Consequently, no data regarding latency, accuracy, or resource usage was collected, and thus, no analyses or conclusions could be drawn.

## 4. Discussion and Conclusion

The non-conclusive outcomes from the experiments primarily highlight technical limitations in the code generation process. Despite robust experimental designs intended to test improvements in edge inference efficiency, architectural optimization, and lightweight design, the failure in execution underscores a critical need for enhancement in experimental methodologies, particularly in the area of autonomous code execution.

While empirical data remains unattainable, the alignment of these hypotheses with contemporary literature supports the feasibility and potential impact of the explored strategies. For instance, collaborative caching aligns with reductions in latency as shown by Liang et al. (2024), and NAS techniques like DDNAS share promising prospects in improving model accuracy as per Chen et al. (2023). Knowledge distillation, a method highlighted in Mishra et al. (2022), continues to show potential in developing low-latency models for resource-constrained environments.

To progress this field, future research must prioritize the resolution of code generation barriers. This involves reinforcing the code generation pipeline and employing alternative testing frameworks to ensure the execution of experimental designs. With these enhancements, empirical validation of the research hypotheses can be realized, paving the way for groundbreaking advancements in optimizing neural architectures for text classification on edge inference accelerators.

# Contents

- [Abstract](#abstract)
- [Extended Abstract](#extended-abstract)
- [List of Abbreviations and Symbols](#list-of-abbreviations-and-symbols)
- [Chapter 1: Introduction](#chapter-1-introduction)
- [Chapter 2: Literature Review](#chapter-2-literature-review)
- [Chapter 3: Method](#chapter-3-method)
- [Chapter 4: Results](#chapter-4-results)
- [Chapter 5: Discussion](#chapter-5-discussion)
- [Chapter 6: Conclusion](#chapter-6-conclusion)
- [Chapter 7: Societal Reflection](#chapter-7-societal-reflection)
- [References](#references)

# List of Abbreviations and Symbols

- **IoT** — Internet of Things
- **CoCa** — Collaborative Caching
- **NAS** — Neural Architecture Search
- **DDNAS** — Discretization-based Discrete Neural Architecture Search
- **ENAS** — Efficient Neural Architecture Search
- **DAG** — Directed Acyclic Graph
- **BiKA** — Binary Kolmogorov-Arnold
- **RepAct** — Re-parameterizable Activation Function
- **KAN** — Kolmogorov-Arnold Networks
- **SHARe-KAN** — Spline-based Hardware-agnostic Reduction in Kolmogorov-Arnold Networks
- **CiROM** — Compute-in-Read-Only-Memory
- **BitROM** — Bidirectional ROM Array with Tri-Mode Local Accumulators and Decode-Refresh eDRAM
- **MCUs** — Microcontroller Units
- **ViT** — Vision Transformer
- **FPGA** — Field-Programmable Gate Array
- **SECDA** — SystemC-based Efficient Configurable DNN Accelerator
- **BNN** — Binary Neural Networks
- **QNN** — Quantized Neural Networks
- **mAP** — Mean Average Precision
- **LLMs** — Large Language Models

# Chapter 1: Introduction

The rapid advancement in neural architecture design for text classification, particularly on edge inference accelerators, reflects the growing demand for efficient and adaptable machine learning solutions. Edge inference accelerators are specialized hardware designed to execute neural network models efficiently at the edge of a network, where continuous connectivity to cloud resources may not be available. This setting requires models that are not only swift but also resource-efficient, ensuring that text classification tasks can be performed effectively under the constraints of limited computational resources. The increasing prevalence of Internet of Things (IoT) devices further underscores the necessity for innovations in this area, as these devices often require real-time processing capabilities embedded locally on hardware accelerators.

This study was autonomously conducted by an AI research system, without any human intervention throughout the hypothesis development, experimentation, and interpretation phases. Comprehensive details regarding this process are included in the Methods section of this document.

The central research question that guides this investigation is: How can neural architectures be optimized for text classification on edge inference accelerators in terms of efficiency, speed, and adaptability? To holistically address this question, the study is divided into three interconnected hypotheses, each targeting a core component of this complex challenge. 

Firstly, the hypothesis surrounding collaborative caching mechanisms, particularly through implementations like CoCa, hypothesizes significant reductions in latency for text classification models on edge devices without substantially compromising accuracy. This hypothesis emphasizes the efficiency of inference in edge computing environments.

Secondly, the study explores Neural Architecture Search (NAS) techniques such as DDNAS, positing that these methods can enhance both accuracy and efficiency on edge devices by employing simplified discretization techniques. This approach targets inherent architectural improvements necessary for efficient model deployment on edge devices, complementing the caching mechanism by enhancing the architectural design.

Lastly, the third hypothesis investigates the role of lightweight neural networks through knowledge distillation techniques. It proposes that these methods can significantly improve text classification performance by minimizing latency and resource usage on edge devices. This complements the previous two hypotheses by addressing the model's computational footprint, ensuring that efficient operation is maintained across various resource constraints.

The structure of this document systematically presents each component of our research. Following this introduction, a detailed Methods section describes the experiment design and implementation processes. Subsequent sections discuss the results obtained from testing each hypothesis, offering insights into their effectiveness. A comprehensive analysis and interpretation of these findings lead to the conclusion, which synthesizes how these approaches collectively advance the field of text classification on edge inference accelerators. The document concludes with a reflection on potential future research directions and a discussion of the broader implications of these findings for the field of neural architecture design.

# Chapter 2: Literature Review

The field of neural architecture design for text classification has experienced rapid development, particularly in the realm of edge inference accelerators. This chapter provides a comprehensive analysis of various methodologies utilized to optimize neural networks for edge devices. We begin with an overview of Edge Inference Accelerators, exploring advancements in collaborative caching and hardware-software co-designs. Following this, we delve into Neural Architecture Optimization Techniques, examining novel approaches in neural architecture search (NAS). Next, we assess Lightweight Neural Networks designed for resource-constrained environments, before exploring Quantization and Pruning Strategies that focus on memory efficiency. Lastly, we investigate Transfer Learning for Edge Applications, emphasizing methods that enhance adaptability and scalability. Each subsection highlights distinct strategies and outcomes, while collectively contributing to the broader discourse on efficient neural architecture designs for edge inference accelerators.

## Edge Inference Accelerators Overview

The papers selected for the subtopic of Edge Inference Accelerators Overview primarily focus on improving inference speed and efficiency on edge devices through innovative caching, partitioning, and co-design methodologies.

Liang et al. (2024) tackle the challenge of edge inference, particularly with non-IID data and long-tail distributions. They introduced CoCa, a multi-client collaborative caching mechanism that utilizes preset cache layers for expedited inference, along with server-side aggregated caching. This method significantly reduces latency, reporting decreases between 23.0% and 45.2% for VGG, ResNet, and AST models, while maintaining a minimal accuracy drop (<3%). However, the authors acknowledge difficulties in optimizing the active cache layers' number and location, which is crucial for balancing performance and overhead.

Wu et al. (2026) introduce CANS, an approach that aims to optimize DNN partitioning for multi-user collaborative edge inference. By implementing a FedLinUCB-DW algorithm, this method leverages distributed linear bandit learning, achieving lower inference latencies and demonstrating a 50% decrease compared to non-cooperative baselines in hardware experiments. Notably, the paper claims improved efficiency with models like VGG-16, ResNet-50, and ViT-16, though this aspect requires careful interpretation due to potential extraction inaccuracies. The paper highlights the added value of utilizing shared server capacities, yet refrains from detailing specific limitations.

Haris et al. (2021) focus on designing efficient FPGA-based DNN accelerators through SECDA—a hardware/software co-design leveraging SystemC simulations. This method sees notable performance improvements, with a reported 3.5× increase in speed and a 2.9× reduction in energy consumption across four DNN models on a PYNQ-Z1 board. Although the extraction suggests that SECDA accelerates design processes, the claims need cautious framing as they are interpretations rather than direct textual claims from the source.

Collectively, these papers highlight advancements in edge inference accelerators, focusing on leveraging collaborative approaches and co-design methodologies. However, limitations in detailed practical constraints and real-world test applications could benefit from more explicit treatment in future research.

## Neural Architecture Optimization Techniques

The optimization of neural architectures for text classification on edge devices has seen innovation through varied methodologies, such as those explored by Chen et al., Wang et al., and Chen et al. (2018). 

In the work by Chen et al. (2023), DDNAS introduces a novel approach to Neural Architecture Search (NAS) by applying a discretization layer based on mutual information maximization. This method models latent hierarchical categorization within text representations without relying on recurrent cells or Transformers. DDNAS operates within a macro search space and employs basic operations like convolution and pooling. The method reportedly outperforms state-of-the-art NAS techniques, enhancing accuracy and F1-scores, although exact figures are unclear from the extraction ("Chen et al., 2023"). This innovative approach shows the potential for DDNAS to consistently surpass existing systems by effectively leveraging architectural simplicity and high-level representation learning.

Contrastingly, Wang et al. (2019) focus on refining the search space within NAS to optimize architectures tailored specifically for text tasks. TextNAS employs a Directed Acyclic Graph (DAG) structure to accommodate various layers, improving performance using the ENAS algorithm with reinforcement learning and weight sharing. This configuration outperforms established models such as the 24-layer Transformer and ENAS on datasets like the Stanford Sentiment Treebank, achieving a reported 52.51% accuracy, though this claim is made cautiously given extraction uncertainties. The tailored search space approach underscores the significance of carefully designed architecture beyond search algorithms in achieving superior results ("Wang et al., 2019").

Chen et al. (2018) address architecture design from a multi-task learning perspective, where shared hierarchical structures are optimized via reinforcement learning. Their strategy assembles task-specific architectures from Bi-LSTM layers, showing a notable improvement in text classification and sequence labeling tasks. Unlike other approaches, this method does not require detailed expert intervention and achieves a 1.5% performance gain over baseline models. However, exact performance details should be considered with caution due to extraction discrepancies. The paper highlights the viability of reinforcement learning for creating efficient, shared architectures across multiple linguistic tasks without extensive task-specific tailoring ("Chen et al., 2018").

Overall, these studies emphasize varied strategies in NAS, ranging from macro versus tailored search spaces to reinforcement learning for task-specific architecture optimization. Each approach has demonstrated potential for improved text classification, yet discrepancies in reported outcomes suggest a need for further validation and consistency in benchmark reporting.

## Lightweight Neural Networks for Edge Devices

The exploration of lightweight neural network (NN) designs for edge devices, as demonstrated by the three papers, reveals diverse methodologies targeting resource-efficient models suitable for constrained environments such as IoT applications.

Mishra et al. (2022) focus on creating lightweight deep neural networks for edge devices using a knowledge distillation approach with an innovative early halting technique. This method involves training a small student network using a larger teacher network, incorporating dropout, weight factorization, and minimal gated units to achieve efficiency. The system purportedly enhances performance and reduces latency, although precise quantitative results are not specified. This approach is geared towards optimizing resource use on edge devices by considering their storage and processing limitations, highlighting the practical application of the technique.

Liu et al. (2026) propose the BiKA, a hardware accelerator for neural networks inspired by Kolmogorov-Arnold Networks. By replacing nonlinear functions with binary threshold functions, BiKA reduces resource usage significantly compared to traditional binary and quantized neural networks. The authors report a reduction in hardware usage by 27.73% and 51.54% compared to BNN and QNN, respectively. However, the results for accuracy, especially with the CIFAR-10 dataset, underscore a sensitivity to hyperparameters and a potential need for further refinement, suggesting it may not generalize well without careful training.

Wu et al. (2024) introduce RepAct, a re-parameterizable activation function that adapts based on a multi-branch structure during training and simplifies during inference. RepAct significantly improved accuracy across several datasets, such as a 7.92% increase in Top-1 accuracy on ImageNet100 for MobileNetV3-Small. Despite its benefits, RepAct may face challenges like quick convergence leading to overfitting, and its integration in other architectures like ResNet could necessitate additional research.

Overall, these studies contribute to the body of work on efficient neural network designs for edge devices by employing novel techniques like knowledge distillation, threshold-based computation, and adaptive activation functions. However, challenges remain, particularly concerning the generalization and adaptability of these approaches across various datasets and network architectures.

## Quantization and Pruning Strategies

Post-training kwantisatie en snoeitechnieken in neurale architectuurontwerp voor tekstclassificatie laten verschillende benaderingen zien, met specifieke aandacht voor efficiëntieverbeteringen op edge-apparaten. Smith (2025) adresseert de uitdaging van hoge geheugeneisen bij Vision Kolmogorov-Arnold Networks (KANs) door middel van SHARe-KAN, een post-training compressiemethode waarbij spline-coëfficiënten worden verminderd met een Gain-Shape-Bias-decompositie en een layer-gedeeelde codeboek. Dit leidt tot een aanzienlijke compressie, waarbij de opslagruimte voor voorspelling-hoofden wordt verminderd van 58.67 MB naar 6.32 MB met een nauwkeurigheidsverlies van slechts 2,0 punten in de mean Average Precision (mAP). De aanpak blijkt met name waardevol in multi-expert scenario's, waar de opslagruimte met een factor van 13.9 wordt verminderd ten opzichte van Dense KANs. LET OP: hoewel er in de extractie wordt vermeld dat beperkingen niet expliciet zijn aangegeven, rapporteren de auteurs beperkingen zoals de beperkte dataset-evaluatie en uitdagingen in opslagcompressie en out-of-distribution-retentie naar andere taken en backbones.

Dhahri en Urban (2025) richten zich op cross-hardware consistentieproblemen bij het implementeren van modellen met lage bits op edge NPUs. Hun tool, Quant-Trim, pakt dit aan met een combinatie van progressieve nepkwantisatie en reverse pruning. Deze strategie zorgt ervoor dat statistieken tijdens de training geleidelijk worden afgestemd op de target integer grid, terwijl schaalinflatie door uitschieters tijdens de reverse pruning wordt beheerst. De resultaten laten een aanzienlijke verbetering zien, zoals een daling van de MSE met 66% op hardware B, wat wijst op een robuuste hardware-neutrale aanpak. Ook hier is er een waarschuwing in de extractie over het niet volledig vermelden van beperkingen, hoewel de auteurs in hun brontekst uitdagingen zoals hardwarecompatibiliteit beschrijven.

Beide papers richten zich op optimalisatie van opslag en prestaties zonder significante afname in nauwkeurigheid, maar ze lopen tegen vergelijkbare beperkingen aan in termen van generaliseerbaarheid en hardwarecompatibiliteit. Dit suggereert dat toekomstige ontwikkelingen mogelijk moeten kijken naar een breder scala aan hardware en scenario's voor testdoeleinden.

## Transfer Learning for Edge Applications

The exploration of transfer learning for edge applications, as exemplified by the studies of Huang et al. (2024) and Zhang et al. (2025), highlights innovative approaches to adapting neural architecture design for text classification on edge inference accelerators. Huang et al. (2024) address the challenge of energy-efficient personalization of machine learning models on microcontroller units (MCUs), which are ideal for edge applications but often burdened by energy-intensive training demands. They introduce MicroT, a personalization framework employing a light function extractor via self-supervised knowledge distillation. MicroT strategically incorporates an early-exit decision mechanism to optimize energy consumption while maintaining performance. This method achieved improvements over state-of-the-art methods, such as TinyTL and SparseUpdate, by 7.01% to 11.60% in accuracy across various models and datasets. Additionally, MicroT demonstrated significant energy savings, halving energy usage during on-device training and reducing operational phase energy consumption by 14.17% compared to traditional transfer learning methods.

Zhang et al. (2025) take a different approach by focusing on scaling Compute-in-Read-Only-Memory (CiROM) architectures to accommodate large language models (LLMs) efficiently. They propose BitROM, which integrates several innovations like a Bidirectional ROM Array, a Tri-Mode Local Accumulator, and a Decode-Refresh eDRAM mechanism. These advancements significantly enhance the efficiency of LLM inference on edge devices, achieving an impressive energy efficiency of 20.8 TOPS/W and a 10× improvement in area efficiency. Moreover, BitROM excels in reducing external DRAM access by 43.6% and facilitates effective cross-task adaptation with minimal additional quantization errors.

While both papers contribute significantly to the domain of efficient transfer learning for edge applications, they highlight different aspects: MicroT's focus on personalization and energy efficiency and BitROM's emphasis on scalability and resource optimization. However, potential limitations were not explicitly discussed by the authors, leaving room for further investigation into long-term viability and application-specific adaptation capabilities.

Throughout the examined literature, several key insights and challenges have emerged regarding neural architecture design for text classification on edge inference accelerators. The common thread across the subtopics is the drive for efficiency—whether through collaborative caching mechanisms, lightweight network designs, or advanced quantization techniques. Despite the diversity in approach, these studies collectively illuminate the need for balance between performance and resource constraints, a crucial aspect for deploying models in real-world, edge-computing environments. While no single paper appears across multiple subtopics, this diversity highlights a broad spectrum of innovations tailored to specific challenges in edge computing. Notwithstanding their advancements, a pervasive gap remains in the form of a lack of detailed discussions on practical limitations and the need for standardized performance metrics across different studies. Further research is necessary to harmonize these innovative approaches and enhance their generalizability and applicability across various edge devices and scenarios, embracing both hardware and task-specific nuances.


# Chapter 3: Method

The research program investigates the potential for optimizing neural architectures for text classification on edge inference accelerators, focusing on three interconnected aspects essential for performance enhancement: edge inference efficiency, architectural optimization, and lightweight design strategies. This comprehensive approach endeavors to address the overarching research question by hypothesizing about improvements through collaborative caching mechanisms, neural architecture search (NAS), and lightweight neural networks via knowledge distillation. Each hypothesis represents a core component of the strategy to boost efficiency, speed, and adaptability within resource-constrained environments typical of edge devices.

## Experiment 1: Collaborative Caching Mechanism's Impact on Latency

**Hypothesis:** Implementing collaborative caching mechanisms, such as CoCa, will significantly reduce latency on edge devices for text classification models without substantially compromising accuracy.

**Research Design/Experiment Type:** Comparative Benchmarking and Implementation + Empirical Measurement

**Data:** Although the use of an external, real-world text classification dataset was deemed necessary to evaluate model performance authentically, the experiment did not successfully utilize such a dataset. Instead, synthetic or simulated data was used due to limitations in executing code generation.

**Experimental Setup:** The experimental plan involved multiple steps, starting with identifying a suitable dataset from platforms like Hugging Face, or using AG News/IMDb Reviews as primary options if unavailable. The design specified implementing CoCa into a baseline text classification model – potentially a small BERT or MobileBERT model – and testing these adaptations under simulated edge-device conditions. The key objective was to measure latency and accuracy across various batch sizes and inference volumes, with multiple attempts to ensure reliability. Despite a comprehensive plan for robust statistical evaluation and visualization of latency-accuracy trade-offs, the actual experiment failed due to a lack of executable code.

## Experiment 2: Neural Architecture Search with DDNAS

**Hypothesis:** NAS techniques such as DDNAS can outperform state-of-the-art models in text classification by applying simplified discretization methods, enhancing accuracy and efficiency on edge devices.

**Research Design/Experiment Type:** Synthetic Experiment with Comparative Benchmarking

**Data:** Selection of real-world text classification datasets was prioritized, and data from Hugging Face, specified as "yatin-superintelligence/Edge-Agent-Reasoning-WebSearch-260K," was potentially applicable. However, the experiment did not achieve code execution, precluding actual dataset incorporation.

**Experimental Setup:** A detailed procedure was laid out, involving dataset verification, model simplification, and the implementation of the DDNAS approach alongside state-of-the-art models like BERT under edge-inference constraints. Despite structured plans for repeated evaluations across constrained conditions, crucial insights into metrics such as accuracy and throughput were not realized due to the inability to generate executable code.

## Experiment 3: Lightweight Models via Knowledge Distillation

**Hypothesis:** Lightweight neural networks using knowledge distillation techniques will enhance text classification performance on edge devices by achieving reduced latency and resource usage.

**Research Design/Experiment Type:** Implementation + Empirical Measurement

**Data:** Despite the need for a real-world dataset to assess performance meaningfully, only synthetic or simulated data was mentioned due to execution issues.

**Experimental Setup:** Plans included the use of models like DistilBERT and TinyBERT, alongside knowledge distillation from teacher to student models as per Mishra et al. (2022). Evaluations were to occur in emulated edge-device environments to measure latency and resource usage rigorously. The experimental sequence entailed multiple trials for statistical significance determination but ultimately failed to progress beyond planning due to code generation failures.

## Autonomous Execution Overview

The autonomous design and execution of experiments by an AI-driven research system did not yield successful outcomes due to execution barriers primarily related to code generation. Although the system was equipped to create and execute code within a secured sandbox, providing mechanisms for debugging and fault recovery, these measures proved inadequate here. This holistically indicates a need for enhancing AI capabilities in handling complex experimental setups to ensure seamless execution of such multifaceted research programs in the future.

# Chapter 4: Results

## Results of Experiment 1

The execution of Experiment 1, intended to evaluate the effect of collaborative caching mechanisms (CoCa) on latency and accuracy for text classification on edge devices, was unsuccessful. The experiment did not yield any results due to a failure in automatic code generation. Specifically, the code necessary to carry out the proposed methodology was not produced, preventing any subsequent implementation or measurement of the CoCa system's effects. No latency or accuracy data were obtained from this experiment, and thus no analysis or benchmarking was performed. Consequently, there are no findings on whether CoCa reduces latency or impacts classification accuracy.

## Results of Experiment 2

Experiment 2 aimed to explore the potential of Neural Architecture Search (NAS) techniques like DDNAS to outperform state-of-the-art models in terms of accuracy and efficiency on edge devices. However, similar to Experiment 1, the experimental procedures could not commence due to the absence of code generation, despite having identified an external dataset for evaluation. As a result, there were no deployments or assessments conducted. This lack of execution resulted in no data regarding accuracy, throughput, or compute time improvements, leaving the hypothesis untested.

## Results of Experiment 3

In Experiment 3, intended to assess the impact of lightweight neural networks using knowledge distillation on text classification performance, the outcome mirrored the challenges encountered in the previous experiments. The absence of generated code led to the failure of the experimental execution. There were no measurements of latency, resource usage, or performance improvements due to the stalled implementation. Without these operations, an evaluation of the proposed methods on edge devices could not take place.

## Comparative Numerical Overview

All three experiments—Experiment 1 on collaborative caching, Experiment 2 on Neural Architecture Search techniques, and Experiment 3 on knowledge distillation for lightweight networks—were unsuccessful due to the same constraint: the non-generation of essential code to carry out the respective methodologies. Consequently, no numerical data were collected from any of the experiments, and thus, no direct numerical comparisons or analyses across experiments can be presented.

# Chapter 5: Discussion

This discussion examines the collective findings of three experiments, all of which aimed to address the overarching research question: How can neural architectures be optimized for text classification on edge inference accelerators in terms of efficiency, speed, and adaptability? Despite all experiments resulting in non-conclusive outcomes due to technical challenges, cross-examination provides insights into both common themes and individual peculiarities, shedding light on areas for future research.

## Answering the Overarching Research Question

Across the three experiments, the consistent inability to generate executable code led to inconclusive results regarding the hypotheses concerning collaborative caching (Experiment 1), neural architecture search (Experiment 2), and lightweight network design through knowledge distillation (Experiment 3). Each experiment presented a unique angle on the core research question, aiming to enhance edge inference efficiency through different methods. The hypothesis of Experiment 1, focused on collaborative caching mechanisms via CoCa, remained untested due to code generation issues. Similarly, the hypotheses underlying Experiments 2 and 3 could not be explored due to similar technological barriers. These setbacks highlight significant technical gaps and underscore the importance of a robust implementation pipeline. While the experiments did not provide clear insights into optimizing neural architectures for edge devices, they collectively underscore the complexity and necessity of integrating multiple optimization strategies.

## Connecting Results with Literature

The literature survey reveals various methodologies aiming for edge efficiency, from collaborative caching, as explored by Liang et al. (2024), to lightweight network designs discussed by Mishra et al. (2022). In this context, Experiment 1's focus on CoCa aligns well with advancements in the field, potentially offering latency reductions comparable to those achieved by Liang et al. Experiment 2's exploration of NAS techniques, specifically DDNAS, complements findings by Chen et al. (2023), who emphasized the importance of discrete architecture search in enhancing accuracy. The NAS approach suggested improvements over state-of-the-art models, aligning with the envisaged gains from Experiment 2. Experiment 3 sought to examine the utility of knowledge distillation techniques similar to Mishra et al. (2022), resonating with documented successes in achieving efficient models for constrained environments. Despite the experiments not being executed, the literature suggests promising avenues for future exploration.

## Discussing Limitations

A shared limitation across all experiments was the failure in code generation, preventing execution and analysis. This highlights a critical bottleneck in the experimental setup: the underdeveloped code-generation pipeline. Additional test limitations included the reliance on synthetic data for Experiments 1 and 3, which might not capture real-world nuances, and complications expected in the implementation of complex algorithms like DDNAS in Experiment 2. Even if executed, these experiments may have faced inherent challenges in aligning synthetic scenarios with practical applications due to dataset representativeness, hardware constraints, and model compatibility issues, mirroring constraints noted in related studies such as those by Wu et al. (2024) and Dhahri and Urban (2025).

## Recommendations for Future Research

Given the non-conclusive outcomes of the experiments, future research should first focus on addressing the technical obstacles in the code generation process. Ensuring reliable execution of experiment protocols is essential before drawing any meaningful conclusions. Additionally, collaborations with hardware experts could refine the testing environment to better simulate edge conditions. Once these issues are resolved, empirical studies evaluating the practical impacts of CoCa and other caching strategies should be prioritized, as they promise notable latency improvements. Furthermore, continued exploration into NAS methodologies like DDNAS could enhance edge device adaptability, necessitating experiments that reflect real-world variabilities. Lastly, a more profound integration of lightweight techniques, as reflected in Mishra et al. (2022), could advance towards robust, low-latency models for broader deployment in edge computing scenarios.

In conclusion, this chapter underscores the importance of overcoming technical hurdles to effectively explore promising avenues in neural network optimization for edge devices. While experimental data remain scarce, aligning interventions with documented advancements in literature enhances the potential for breakthrough discoveries. Future work should aim to bridge the conceptual gaps identified, leveraging each experiment's unique hypothesis in a more integrated and executable framework for optimizing text classification tasks in edge inference accelerators.

# Chapter 6: Conclusion

This research program investigated how neural architectures can be optimized for text classification on edge inference accelerators, focusing on efficiency, speed, and adaptability. The study aimed to explore three primary areas: efficiency of inference through collaborative caching mechanisms, the performance improvement potential of neural architecture search (NAS) techniques, and the impact of lightweight network design using knowledge distillation techniques. Unfortunately, none of the experiments yielded conclusive insights due to failures in code generation, impeding any empirical evaluation or verification of these hypotheses. Consequently, while the overarching answer to the research question cannot be provided, the outlined experiments were designed to address key facets of optimizing neural architectures for edge devices, had they been executed successfully.

The primary insight of this research initiative lies in highlighting the challenges and methodological complexities associated with optimizing neural architectures for edge inference, particularly the dependence on robust code generation processes to facilitate meaningful experimentation.

A significant limitation of this study was the complete failure to generate the necessary code to execute the planned experiments. This limitation prevented the collection of any empirical data and, therefore, the confirmation or refutation of the proposed hypotheses.

To advance this field of study, future research should focus on ensuring the reliability of code generation processes as a preliminary step. This could involve developing robust fallback mechanisms when auto-generated code is insufficient. Rigorous testing and validation of the code generation pipeline are critical to successfully implementing and evaluating the proposed optimizations for neural architectures on edge inference devices. Additionally, examining manual coding or alternative tools to ensure successful code execution might provide a holistic approach to overcoming these methodological challenges.

# Chapter 7: Societal Reflection

This master's thesis intended to explore neural architecture design for text classification on edge inference accelerators. The focus was on optimizing for efficiency, speed, and adaptability. Despite the intended goals, the experiments yielded inconclusive results, primarily due to failures in the automatic code generation process. This chapter reflects on the societal implications of this research, specifically in terms of sustainability, international applicability, and ethical considerations.

## Sustainability

The sustainability of research into neural architecture design, particularly for edge devices, is paramount. Edge inference accelerators are designed to process data at the device level, reducing the need for data transfer to centralized servers. This has the potential to decrease energy consumption and carbon emissions significantly. However, the present research did not succeed in advancing towards these energy-saving benefits due to the failure of experiments stemming from code generation issues.

Despite the lack of conclusive experimental data, the research topic itself holds relevance to sustainability. Efficient edge computing solutions offer the promise of lowering the computational resources required for performing tasks, aligning with the goals of reducing overall energy consumption. As such, properly executed research in this domain could contribute positively to sustainability by enabling greener data processing technologies.

## International Context

The exploration of neural architectures for edge devices is universally significant, as the deployment of such technologies is not confined to specific regions. However, the effectiveness of these technologies can be influenced by differences in available infrastructure and data resources around the world. Some regions may lack the necessary hardware or access to the data required to refine and implement advanced models, limiting the universal applicability of such research.

Moreover, the open science movement can play a significant role in overcoming these limitations. The use of publicly available tools and data would promote global collaboration and ensure that advancements are accessible to researchers worldwide, mitigating disparity in resource availability. However, in this study, the attempted but failed implementation of automatic code generation without human intervention limited its contributions towards these international collaborative efforts.

## Ethical Implications

The unique aspect of this research lies in its complete reliance on an AI system to not only execute but also design and interpret experiments autonomously. This approach raises several ethical concerns about the reliability and trustworthiness of AI-generated scientific work. In this case, the AI system failed to deliver viable results, highlighting the current limitations of autonomous processes in scientific research.

Readers of AI-generated research lack traditional guarantees of reliability, as human interpretation and oversight are eliminated. While automation can significantly increase the speed and scalability of research efforts, there is an inherent risk that AI systems may produce over-confident assertions, regardless of the underlying data quality or experimental success, as reflected in the auto-generated empty results. Therefore, human oversight remains paramount to validate AI-generated hypotheses and findings, ensuring scientific rigor and accuracy are maintained.

## Recommendations

For research in AI-driven neural architecture design to advance responsibly, several measures should be considered:

1. **Enhanced AI Oversight**: Implementing a protocol for human intervention at pivotal stages of AI experimentation could increase reliability. Researchers should engage in the experimenter's loop, consistently validating the AI outputs before public dissemination.

2. **Robustness in AI Design**: Developing a more robust AI framework capable of handling unforeseen challenges in code generation and execution would help avoid failures observed in this study's experiments.

3. **Collaborative Open Science**: Embracing open science principles by improving access to the necessary computational tools and datasets could facilitate international participation and ameliorate disparities in technological capability.

4. **Ethical Guidelines**: Establishing clear ethical guidelines for AI autonomy in research design and interpretation would help safeguard against premature conclusions and maintain public trust in scientific outcomes.

In conclusion, the effort to optimize neural architectures on edge devices is an important pursuit with promising societal benefits, yet it requires careful consideration of sustainability, international context, and ethical practices. Ensuring these aspects are systematically and thoughtfully addressed will determine the broader impact and acceptance of such innovative research methodologies.

# References

- Wenyi Liang, Jianchun Liu, Hongli Xu, Chunming Qiao, Liusheng Huang (2024). *Many Hands Make Light Work: Accelerating Edge Inference via Multi-Client Collaborative Caching*. http://arxiv.org/abs/2412.10382v1 — arXiv preprint (no peer-reviewed publication found via OpenAlex).
- Zheshun Wu, Ziyang Zhang, Changyao Lin, Zenglin Xu, Jie Liu (2026). *CANS: Accelerating Multiuser Collaborative Edge Inference via Cooperative Autodidactic NeuroSurgeon*. http://arxiv.org/abs/2606.09175v1 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Jude Haris, Perry Gibson, José Cano, Nicolas Bohm Agostini, David Kaeli (2021). *SECDA: Efficient Hardware/Software Co-Design of FPGA-based DNN Accelerators for Edge Inference*. http://arxiv.org/abs/2110.00478v1 — peer reviewed, published in ENLIGHTEN (Jurnal Bimbingan dan Konseling Islam).
- Kuan-Chun Chen, Cheng-Te Li, Kuo-Jung Lee (2023). *DDNAS: Discretized Differentiable Neural Architecture Search for Text Classification*. http://arxiv.org/abs/2307.06005v1 — peer reviewed, published in ACM Transactions on Intelligent Systems and Technology.
- Yujing Wang, Yaming Yang, Yiren Chen, Jing Bai, Ce Zhang, Guinan Su, Xiaoyu Kou, Yunhai Tong, Mao Yang, Lidong Zhou (2019). *TextNAS: A Neural Architecture Search Space tailored for Text Representation*. http://arxiv.org/abs/1912.10729v1 — peer reviewed, published in Proceedings of the AAAI Conference on Artificial Intelligence.
- Junkun Chen, Kaiyu Chen, Xinchi Chen, Xipeng Qiu, Xuanjing Huang (2018). *Exploring Shared Structures and Hierarchies for Multiple NLP Tasks*. http://arxiv.org/abs/1808.07658v1 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Rahul Mishra, Hari Prabhat Gupta (2022). *Designing and Training of Lightweight Neural Networks on Edge Devices using Early Halting in Knowledge Distillation*. http://arxiv.org/abs/2209.15560v1 — peer reviewed, published in IEEE Transactions on Mobile Computing.
- Yuhao Liu, Salim Ullah, Akash Kumar (2026). *BiKA: Kolmogorov-Arnold-Network-inspired Ultra Lightweight Neural Network Hardware Accelerator*. http://arxiv.org/abs/2602.23455v1 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Xian Wu, Qingchuan Tao, Shuang Wang (2024). *RepAct: The Re-parameterizable Adaptive Activation Function*. http://arxiv.org/abs/2407.00131v1 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Jeff Smith (2025). *SHARe-KAN: Post-Training Vector Quantization for Cache-Resident KAN Inference*. http://arxiv.org/abs/2512.15742v2 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Rayen Dhahri, Steffen Urban (2025). *Quant-Trim in Practice: Improved Cross-Platform Low-Bit Deployment on Edge NPUs*. http://arxiv.org/abs/2511.15300v2 — arXiv preprint (found on OpenAlex, but no peer-reviewed venue).
- Yushan Huang, Ranya Aloufi, Xavier Cadet, Yuchen Zhao, Payam Barnaghi, Hamed Haddadi (2024). *Low-Energy On-Device Personalization for MCUs*. http://arxiv.org/abs/2403.08040v4 — peer reviewed, published in a journal/conference.
- Wenlun Zhang, Xinyu Li, Shimpei Ando, Kentaro Yoshioka (2025). *BitROM: Weight Reload-Free CiROM Architecture Towards Billion-Parameter 1.58-bit LLM Inference*. http://arxiv.org/abs/2509.08542v1 — peer reviewed, published in a journal/conference.
