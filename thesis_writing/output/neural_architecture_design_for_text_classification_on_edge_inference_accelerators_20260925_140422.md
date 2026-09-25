# How can neural architecture design be optimized for efficient text classification on edge inference accelerators?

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

This master thesis explores the optimization of neural architecture design for efficient text classification on edge inference accelerators, aiming to enhance performance while minimizing latency in resource-constrained environments like IoT systems. The research investigates three core hypotheses: the impact of multi-client collaborative caching mechanisms (CoCa) on reducing latency, the effectiveness of Decentralized Differentiable Neural Architecture Search (DDNAS) versus traditional NAS techniques, and the performance benefits of knowledge distillation in lightweight neural networks. Experiments were conducted to evaluate these strategies; however, technical errors such as dataset handling inconsistencies, missing modules, and implementation challenges prevented conclusive results. The research underscores the significant potential of these approaches but highlights the necessity for robust technical infrastructure to achieve successful experimentation. Future work should focus on resolving these technical barriers, refining experimental designs, and exploring alternative lightweight models to fully harness the capabilities of neural architectures on edge devices.

**Keywords:** neural architecture, text classification, edge inference accelerators, collaborative caching, lightweight networks

# Extended Abstract

## 1. Introduction

With the proliferation of smart devices and the necessity for low-latency applications, the optimization of neural architecture design for text classification on edge inference accelerators has garnered significant research interest. These edge devices, characterized by limited resource availability, require efficient computation methods that balance performance and resource use. This study investigates how neural architecture designs can be optimized to enhance the efficiency of text classification on these devices. The research explores three strategies: collaborative caching mechanisms, advanced neural architecture search techniques, and the use of lightweight neural networks through knowledge distillation.

## 2. Methodology

This investigation consists of three interrelated experiments, each targeting a specific facet of neural architecture optimization for text classification on edge devices:

### Experiment 1: Collaborative Caching Mechanisms (CoCa)

The first hypothesis is that implementing multi-client collaborative caching mechanisms can significantly reduce inference latency without sacrificing accuracy. A comparative benchmarking approach was used, with synthesized data replacing the AG News dataset due to loading issues. A baseline neural network was simulated on edge accelerators first without, then with CoCa, to evaluate variations in latency and accuracy. However, inconsistencies in input sizes caused errors during output processing, leading to inconclusive results after four attempts.

### Experiment 2: Decentralized Differentiable Neural Architecture Search (DDNAS)

The second hypothesis examines whether DDNAS can outperform traditional Neural Architecture Search (NAS) methods in terms of accuracy and F1-scores for text classification tasks on edge devices. This experiment aimed to implement both DDNAS and traditional NAS, using a literature-recognized dataset from Hugging Face. However, the 'onnxscript' module necessary for model conversion was missing, preventing execution on edge devices, and thus, no results were obtained after four attempts.

### Experiment 3: Knowledge Distillation with Lightweight Neural Networks

The third hypothesis proposes that knowledge distillation methods can maintain or enhance performance while reducing latency. This experiment adopted a comparative benchmarking approach with a synthetic dataset due to AG News dataset access issues. A lightweight neural network was evaluated before and after applying knowledge distillation. Errors in layer configuration inhibited valid results, despite four attempts.

## 3. Results

The results were inconclusive across all experiments due to significant technical challenges:

- **Experiment 1** faced input length inconsistencies that precluded reliable latency and accuracy metrics.
- **Experiment 2** encountered issues with module dependencies, prohibiting model conversion and subsequent performance evaluation.
- **Experiment 3** suffered from network layer configuration errors, which prevented benchmarking.

These experiments highlight procedural errors and technical hurdles inhibiting the comprehensive assessment of the proposed hypotheses.

## 4. Discussion and Conclusion

Despite the promising conceptual framework, this study failed to produce conclusive data due to technical impediments in experiment execution. Experiment 1 struggled with input processing errors, Experiment 2 with missing conversion modules, and Experiment 3 faced configuration challenges—all representing common obstacles in edge deployment practices outlined in existing literature. Addressing these technical issues is paramount for future research. Effective dataset handling, module compatibility assurance, and consistency in neural network configurations are critical pathways to unlocking the potential of neural architecture optimization on edge inference accelerators.

The research underscores the necessity of addressing technical limitations to harness the latent capabilities of neural architectures in edge settings. Future enhancements should focus on mitigating these execution barriers while considering alternative and emerging techniques such as quantization and advanced lightweight designs. Such efforts are vital for refining the implementation and efficacy of neural architectures on edge devices, potentially paving the way for substantial improvements in real-time text classification performance.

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

- **CoCa** — Collaboration Caching Mechanisms
- **DDNAS** — Decentralized Differentiable Neural Architecture Search
- **NAS** — Neural Architecture Search
- **VGG** — Visual Geometry Group
- **ResNet** — Residual Network
- **AST** — Audio Spectral Transformer
- **BNN** — Binary Neural Networks
- **QNN** — Quantized Neural Networks
- **ViT** — Vision Transformer
- **FPGA** — Field-Programmable Gate Array
- **SECDA** — Simultaneous Execution and Composition for DNN Accelerators
- **ENAS** — Efficient Neural Architecture Search
- **Bi-LSTM** — Bidirectional Long Short-Term Memory
- **MCU** — Microcontroller Unit
- **CiROM** — Compute-in-Read-Only-Memory
- **TOPS/W** — Trillion Operations Per Second Per Watt
- **mAP** — Mean Average Precision
- **MSE** — Mean Squared Error

# Chapter 1: Introduction

The rapid advancement of neural architecture design for text classification has emerged as a critical area of research, particularly concerning its implementation on edge inference accelerators. These accelerators are pivotal in facilitating real-time processing on edge devices that are resource-constrained, such as IoT systems, by proposing optimizations that enhance efficiency without significantly compromising performance. Given the rising importance of edge computing, driven by the proliferation of smart devices and the need for low-latency applications, the efficient design and deployment of neural networks in such environments is increasingly relevant. Existing literature reveals a spectrum of innovative strategies addressing this challenge, from collaborative caching mechanisms to neural architecture search techniques, and the adoption of lightweight neural networks for optimal performance on edge hardware.

This research, along with its hypotheses, experiments, and interpretations, was autonomously conducted by an AI research system, independent of human intervention during the implementation phase. Detailed procedural descriptions are presented in the Methodology section.

The overarching research question guiding this investigation is: "How can neural architecture design be optimized for efficient text classification on edge inference accelerators?" This is explored through three strategic hypotheses that coalesce to form a comprehensive investigative framework:

1. **Collaborative Caching Mechanisms:** The first hypothesis proposes that implementing multi-client collaborative caching mechanisms (CoCa) can significantly reduce latency without causing a substantial accuracy decline in neural networks deployed on edge inference accelerators. This component aims to tackle speed and efficiency, integral aspects of deploying neural models on edge devices.

2. **Neural Architecture Search Techniques:** The second hypothesis posits that DDNAS, an advanced neural architecture search approach, will surpass traditional NAS techniques regarding accuracy and F1-scores for text classification tasks on edge devices. This hypothesis dovetails with the goals of the first by providing a framework that can enhance the effectiveness of caching implementations, thus harmonizing search techniques with deployment efficiency.

3. **Lightweight Neural Networks:** The third hypothesis suggests that utilizing knowledge distillation for lightweight neural networks, such as the methodology developed by Mishra et al. (2022), will improve performance while sustaining low latency. By optimizing network design efficiency, this phase complements the speed and structural optimization strategies of the previous hypotheses, fostering a synergetic improvement process.

The combination of these hypotheses facilitates a holistic understanding of how optimizations intersect to streamline neural architecture design for edge inference tasks. The collaborative approach underscores the significance of integrating various methodological innovations to address the dynamics of efficient edge computing environments.

The document proceeds with a literature review that sets the foundation for subsequent explorations, reflecting on existing methods and their implications. Following this is the Methodology section, detailing the experimental designs used to test the hypotheses. Results are then presented, offering insights into the effectiveness of the proposed strategies, which are further discussed and interpreted in the subsequent Discussion section. The document concludes with contributions to the field, potential limitations, and directions for future research, ensuring a comprehensive analysis of neural architecture optimization on edge inference accelerators.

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

This research aims to optimize neural architecture design for efficient text classification on edge inference accelerators. The overarching inquiry is addressed through three interconnected experiments, each focusing on distinct but complementary aspects of the problem. The first experiment investigates the potential of collaborative caching mechanisms to reduce latency without compromising accuracy. The second experiment evaluates the effectiveness of Decentralized Differentiable Neural Architecture Search (DDNAS) compared to traditional Neural Architecture Search (NAS) techniques. The third experiment examines whether the application of knowledge distillation with lightweight neural networks can maintain or improve performance while ensuring low latency. Together, these experiments explore caching methodologies, architecture optimization techniques, and lightweight network designs to develop a comprehensive understanding of efficiency improvements in text classification tasks on edge devices.

## Experiment 1: Collaborative Caching Mechanisms

**Hypothesis**: Implementing multi-client collaborative caching mechanisms (CoCa) will significantly reduce latency without substantial accuracy deterioration for neural networks deployed on edge inference accelerators.

**Research Design and Type**: This experiment employed a comparative benchmarking approach with simulation to assess the impact of collaborative caching (CoCa) on neural networks.

**Data**: Although an external dataset was initially considered necessary to ensure realism, the experiment ultimately resorted to using synthetically generated data due to issues with the AG News dataset loading. This decision was made following the rationale that using representative data is crucial for mirroring actual deployment challenges.

**Experimental Setup**: The experiment involved constructing a baseline neural network for text classification and running it on a simulated edge inference accelerator without CoCa, thereby establishing control metrics for latency and accuracy over ten trials. Subsequently, a simulated CoCa mechanism was integrated into the network before redeploying. The experimental failure occurred during accuracy measurement due to inconsistent input sizes, resulting in invalid output scores. Consequently, reliability in assessing the effects of CoCa could not be confirmed.

**Attempts**: The experiment required four attempts to implement the code, but no successful results were achieved.

## Experiment 2: Decentralized Differentiable Neural Architecture Search (DDNAS)

**Hypothesis**: DDNAS will outperform traditional NAS techniques in terms of accuracy and F1-scores for text classification tasks when applied on edge inference accelerators.

**Research Design and Type**: This experiment used comparative benchmarking with implementation to contrast DDNAS and traditional NAS methodologies.

**Data**: The dataset utilized was derived from the Hugging Face dataset "Karavet/ILUR-news-text-classification-corpus." However, issues arose due to the inability to load the correct module for model conversion to ONNX format, which is essential for model execution on edge devices.

**Experimental Setup**: The setup began with verifying and downloading a suitable text classification dataset, followed by the implementation of DDNAS and traditional NAS methods specific to the task. The models were to be converted for edge inference, but a missing module ('onnxscript') led to a failure to export models for comparison. Hence, performance metrics could not be evaluated.

**Attempts**: Like Experiment 1, this required four attempts and failed to yield successful outcomes.

## Experiment 3: Knowledge Distillation with Lightweight Neural Networks

**Hypothesis**: Using knowledge distillation with lightweight neural networks will enhance performance while maintaining low latency on edge devices.

**Research Design and Type**: A comparative benchmarking approach was adopted to measure the impact of the knowledge distillation method on neural network performance. 

**Data**: A synthetic dataset was used following a failure to load the AG News dataset due to an invalid URI, resulting in the necessity for simulated data.

**Experimental Setup**: This experiment entailed evaluating a lightweight neural network as a baseline. Knowledge distillation was then applied, using a larger teacher model for guidance. The experiment aimed to benchmark the performance and latency. It suffered a critical error in matrix multiplication during layer processing, precluding valid results from being obtained.

**Attempts**: The experiment was attempted four times, but did not produce conclusive results.

In summary, the AI-driven autonomous system developed and attempted to execute these experiments, yet all encountered significant errors that resulted in inconclusive outcomes. The methodology relied on sandboxed execution with automatic error recovery; however, impediments such as dataset and module inconsistencies hindered successful experimentation. Future iterations must focus on resolving these technical challenges to properly evaluate the proposed hypotheses.

# Chapter 4: Results

## Results of Experiment 1

The first experiment aimed to assess the impact of multi-client collaborative caching mechanisms (CoCa) on latency and accuracy in neural networks deployed on edge inference accelerators. The experiment was unable to succeed due to challenges in processing output scores during accuracy measurement. Specifically, loading the AG News dataset failed, prompting the use of a synthetic dataset. Subsequently, an inconsistency in input lengths led to errors in performance testing, and therefore, no valid metrics for latency or accuracy could be collected. The experimental output data were unavailable, rendering this experiment inconclusive for the originally posed research question.

## Results of Experiment 2

The second experiment was designed to evaluate whether the Dynamic Differentiable Neural Architecture Search (DDNAS) outperforms traditional Neural Architecture Search (NAS) techniques concerning accuracy and F1-scores in text classification tasks on edge inference accelerators. This experiment also failed to produce valid results due to a missing 'onnxscript' module, hindering model conversion to an ONNX format. As a result, no comparison of accuracy and F1-scores between DDNAS and traditional NAS techniques could be made. The error in module usage precluded effective execution, and thus, output data supporting the research question was not obtained.

## Results of Experiment 3

The third experiment investigated whether implementing knowledge distillation with lightweight neural networks, as described by Mishra et al. (2022), enhances performance while maintaining low latency on edge devices. This experiment, too, did not succeed due to a shape mismatch error in the linear layer of the neural network implementation, preventing valid results. Attempts to load the AG News dataset also failed because of an invalid URI, and a synthetic or malformed dataset was used instead. Consequently, the study did not yield any useful metrics, such as accuracy or latency, to address the research hypothesis.

## Comparative Summary

Across the three experiments, while each failed to deliver conclusive results, specific issues arose consistently that hindered proper execution. Experiment 1 was thwarted by input length inconsistencies, preventing latency and accuracy assessments. Experiment 2 did not advance past the model conversion stage due to a missing 'onnxscript' module, precluding accuracy measurements. Lastly, Experiment 3 encountered a layer size mismatch, which terminated accurate evaluation processes. Without complete datasets or valid computational workflows, reliable numerics comparing latency or accuracy could not be derived from any of the three experiments.

# Chapter 5: Discussion

## Synthesis of Findings

Across the three experiments examining neural architecture design for text classification on edge inference accelerators, none yielded conclusive results due to technical issues or design limitations. Experiment 1, focused on the implementation of multi-client collaborative caching (CoCa), was not able to conclusively determine whether CoCa reduces latency without compromising accuracy due to a processing error in the accuracy measurement. Experiment 2 aimed to compare the Discretized Differentiable Neural Architecture Search (DDNAS) against traditional NAS techniques and was inconclusive as well, attributed to a missing module during model conversion. Meanwhile, Experiment 3, which presented knowledge distillation techniques to optimize lightweight neural networks, failed due to implementation errors in the network layer configuration. Collectively, this lack of results suggests significant procedural and technical adjustments are necessary to address the overarching research question of optimizing neural architecture for efficient text classification on edge inference accelerators.

## Relation to Literature

The challenges encountered in the experiments are reflective of some key concerns identified in the literature. In particular, the reliance on robust dataset handling, accurate model conversion methods, and consistent data processing are critical components often cited as fundamental in computational neural architecture research. Liang et al. (2024) and Wu et al. (2026) demonstrate specific challenges with cache optimization and multi-user collaboration, which aligns with the difficulties faced in Experiment 1. Similarly, the advantages of employing advanced neural architecture search strategies, as explored by Chen et al. (2023), were partially mirrored in Experiment 2's focus, although hardware compatibility issues were not unforeseen. Moreover, Mishra et al. (2022) laid groundwork in knowledge distillation approaches that resonate with our intentions in Experiment 3, yet practical application still demands precise implementation. These benchmarks from the literature confirm the direction of the proposed experiments but also highlight where further refinement is both feasible and necessary.

## Limitations

The core limitations were consistent across the experiments: primarily, technical execution errors and dataset handling inefficiencies. Specifically, Experiment 1 failed due to inconsistent input lengths, Experiment 2 because of a missing ONNX module, and Experiment 3 encountered errors in matrix multiplication shapes, all severely impacting the ability to derive meaningful conclusions. Moreover, reliance on synthetic datasets due to failed attempts in loading external datasets restricts the generalizability and applicability of the results. These limitations underscore a common theme within edge-based systems research highlighted by Dhahri and Urban (2025) regarding deployment environments that diverge considerably from controlled simulations.

## Recommendations for Future Research

To overcome the discussed challenges, future research should adopt the following strategies: firstly, ensure proper setup for dataset processing and verification to maintain consistency in input dimensions, which was a prevailing issue in Experiment 1. Integrating robust error handling for ONNX modules as encountered in Experiment 2’s model conversion process is critical. Further, alignment of network layers consistent with best practices in computational dimensions should resolve issues similar to those faced in Experiment 3. Given the partial progress made, a repeated execution following these corrections could potentially yield the intended insights. Additionally, considering alternative lightweight architecture designs articulated by Liu et al. (2026) and the quantization techniques by Smith (2025), could enhance the performance and experimental outcomes. Ultimately, thorough iterative improvements, supplemented by emerging literature, will be crucial in advancing efficient neural architecture designs on edge platforms.

# Chapter 6: Conclusion

The overarching research question addressed in this study was: How can neural architecture design be optimized for efficient text classification on edge inference accelerators? Our exploration was centered on enhancing design efficiencies across three key areas: collaborative caching mechanisms, neural architecture search techniques, and lightweight network designs using knowledge distillation. Unfortunately, issues in execution prevented conclusive outcomes; however, the attempted experiments highlighted potential avenues for addressing efficiency challenges in such architectures.

The principal contribution of this research lies in its framework for exploring multifaceted optimization approaches towards enhancing text classification on edge devices. This program proposes a synthesized path for potential advancements through innovative methods that could significantly reduce latency and maintain or improve accuracy, even with the setbacks faced during experimentation.

The most significant limitations arose from technical failures in experimental execution, such as errors in data processing and module dependencies, resulting in non-conclusive results. These indicate crucial areas where technical robustness must be augmented to competently assess architectural improvements.

For future research, it is essential to address the identified technical issues. Ensuring consistent input structures and resolving module dependencies should be a priority. Implementing robust dataset processing and utilizing diverse model conversion tools will help avoid pitfalls. Additionally, novel experimental setups should incorporate thorough pre-validation of both datasets and system environments to facilitate successful outcome assessments and comparisons. Bridging such gaps will strengthen the establishment of effective strategies in neural architecture designs for edge inference accelerators.

# Chapter 7: Societal Reflection

The exploration of neural architecture design for text classification on edge inference accelerators holds significant societal implications, extending across dimensions of sustainability, international applicability, and ethical integrity. This societal reflection delves into these aspects, with a focus on the challenges and impacts inherent to the research endeavors and the autonomous AI-driven nature of the project.

## Sustainability

The primary focus of this research lies in optimizing neural architectures for efficient text classification on edge devices. This aligns intrinsically with sustainability goals by potentially reducing the computational and energy footprints of AI models. Edge inference accelerators are designed to perform AI tasks with minimal power requirements, which is crucial as the deployment of AI systems becomes increasingly ubiquitous. However, the execution of such research, especially involving complex neural architecture search (NAS) techniques and simulations on edge accelerators, can be computationally intensive in its initial phases. Each experiment, albeit inconclusive in this project, demands considerable energy for tasks such as model training, dataset manipulation, and error debugging — all of which constitute a non-negligible energy footprint, particularly when errors such as inconsistent input lengths or Path issues arise.

Despite these energy costs, the overarching aim is to achieve a net gain in sustainability by enabling text classification tasks to be conducted more efficiently on low-power devices. This transition would alleviate the demand for high-performance infrastructure, thus reducing the overall carbon footprint from data centers and centralized cloud computing environments.

## International Context

The universal application of neural architecture design for edge accelerators hinges on the accessibility of necessary datasets, computational resources, and development tools. This research encountered barriers such as failed dataset loading due to invalid URIs and module errors, highlighting potential disparities in resource availability that can affect research reproducibility and applicability across different regions. Public datasets like AG News are pivotal for the global research community; thus, any accessibility issues can limit the widespread applicability of research findings.

Moreover, the use of tools and frameworks such as ONNX, which experienced a ModuleNotFoundError in this project, suggests reliance on specific technical infrastructures and community-supported frameworks. Consequently, regions with limited access to these resources may face challenges in replicating and building upon such research, posing a barrier to the democratization of AI technology. Open Science initiatives could mitigate some of these challenges by ensuring that necessary resources, tools, and datasets are open and accessible to researchers worldwide.

## Ethical Implications

This project was autonomously executed and interpreted by an AI system, raising critical ethical considerations about the guarantees of reliability and trustworthiness in AI-generated scientific work. The lack of human oversight during the execution phase poses questions about the validity and reliability of research findings, particularly when dealing with non-conclusive results. Without human intervention to validate and interpret these outcomes, there's a risk that AI systems could report results that appear more definitive or confident than warranted by the actual data and findings.

The ethical onus lies in ensuring that AI-driven research is conducted under adequate human supervision and validation. Assigning human curators or reviewers would help authenticate results, ensuring that the AI's autonomously-generated interpretations are sound and justifiable before dissemination. Furthermore, these issues underscore the need for transparency in AI processes and outputs, whereby the limitations and error margins of AI-generated work are openly acknowledged.

## Suggestions for Improvement

To responsibly advance this domain of research, enhancements in both computational and ethical frameworks are imperative. First, streamlining the computational architecture with robust error-checking mechanisms could reduce the unintended energy consumption from errors and re-runs, adhering to sustainability targets. Furthermore, strengthening collaborative efforts through open access tools and datasets can mitigate international discrepancies in research capabilities and resource access.

Additionally, incorporating a hybrid framework involving AI and human oversight during key phases of research can ensure the credibility and ethical integrity of AI-powered scientific investigations. Establishing guidelines for AI confidence reporting and facilitating human-AI collaborative interpretation of results will fortify the dependability of published work, ultimately fostering trust in AI-driven research. 

Collectively, by addressing these areas, the research community can better harness the potential of AI while ensuring its contributions are environmentally, ethically, and socially responsible.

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
