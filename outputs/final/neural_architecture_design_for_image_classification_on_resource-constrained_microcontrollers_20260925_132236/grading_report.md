# Grading Report — neural architecture design for image classification on resource-constrained microcontrollers

*Assessed by an AI agent against the official UGent rubric for the master's dissertation (Faculty of Engineering and Architecture). This assesses the autonomously generated document itself — see the "Not applicable" section below for criteria that assess human conduct and could not be judged from the document alone.*

## Summary

The thesis document comprehensively engages with the problem of optimizing neural architectures for microcontrollers, delivering a robust literature review and insightful societal reflection. However, technical issues during implementation limit the validity of its empirical findings, notably in Experiments 1 and 3, and necessitate future research to address library integration challenges. Strengths lie in the critical synthesis of literature and clear communication, while improvements are needed in the systematic application of methodologies and dealing with technical uncertainties.

*A second, independent pass reviewed this assessment for inconsistency (the same underlying fact framed as a weakness in one criterion and a strength in another) and unwarranted leniency, and adjusted the following:*
- Justifying Choices level modified from 'Good or Very Good' to 'Sufficient' due to reliance on simulated environments and unresolved technical issues.
- Scientific Integrity level modified from 'Good or Very Good' to 'Sufficient' due to concerns about real-world reproducibility.

## Notable Gaps

- Experimenten 1 en 3 leveren geen gegevens door technische fout met de 'torchvision' bibliotheek, waardoor conclusies over die hypotheses niet mogelijk zijn.

## Assessed Criteria

*Independently search for relevant and up-to-date information and critically process it.*

### Research — **Good or Very Good**

The literature review covers a wide range of techniques relevant to neural architecture optimization for microcontrollers, citing multiple recent and relevant sources such as PrototypeNAS, Adaptive Sparsity Loss, and Network Slimming. While comprehensive, it presumes a high-level understanding of the topics without simplifying for a non-specialist audience.

### Processing and critical analysis — **Good or Very Good**

The document provides a thorough critical analysis of the literature, with a functional comparison of the results from the literature. For instance, it juxtaposes the claims about PrototypeNAS with the experimental evidence found in the study itself, questioning discrepancies.

*Formulate a research question, starting from a technical-scientific problem within the own engineering discipline.*

### Insight into the problem statement — **Good or Very Good**

The introduction situates the problem statement well within the state of the art, emphasizing the challenges and significance of deploying neural networks on microcontrollers in IoT contexts.

### Formulation of the research question — **Good or Very Good**

The research question is clearly formulated based on extensive reflection of the problem statement, with hypotheses that seek to address different facets of optimization strategies.

*Apply a creative and/or innovative, appropriate solution methodology.*

### Organizational skills and application — **Insufficient or Weak**

Despite zero design rounds required, the consistent need for multiple quality rounds across both experiments suggests difficulty in executing the methodology correctly. This indicates issues with systematic execution and adjustment to unexpected technical challenges.

### Quality of the methodology — **Sufficient**

The methodology relies primarily on standard techniques such as CNN slimming and PrototypeNAS without innovating or adapting these approaches creatively. Despite the implementation challenges, it stands within the typical standard of neural architecture optimization methods.

*Integratively apply advanced knowledge of the own engineering discipline to the given problem.*

### Applying knowledge — **Good or Very Good**

The application of deep learning knowledge to optimize neural architectures on microcontrollers reflects a high level of discipline mastery, effectively employing knowledge relevant to both computational and practical constraints.

### Implementation — **Insufficient or Weak**

Given recurrent execution difficulties and reliance on simulated data due to library issues, the implementation did not fully meet expectations. It was not adequately tested in real-world conditions, which impacts the reliability of the results obtained.

*Problem-solving thinking under uncertain and/or conflicting conditions, with attention to the appropriate level of abstraction.*

### Conceptual problem-solving thinking — **Sufficient**

The methodology development shows some consideration of different abstraction levels when approaching neural architecture optimization but does not fluidly switch abstraction levels in response to evolving methodological challenges.

### Dealing with uncertainty — **Sufficient**

The document reports on uncertainties like library dependencies and dataset availability. However, solutions offered are minimal and rely heavily on simulated conditions without developing comprehensive strategies to address these uncertainties.

*Critically interpret and validate own results, write them down, summarize them, and clearly communicate them orally in English while substantiating the decisions made.*

### Justifying the choices made — **Sufficient**

While some decisions are well-justified, the overarching reliance on simulated environments due to unresolved technical issues undermines the robustness of justifications provided for certain methodological choices.

### Critical analysis — **Good or Very Good**

Analysis of results consistently demonstrates a critical mindset, explicitly acknowledging and evaluating the limitations of the experimental design and execution, as well as systematically revisiting the validity of the initial hypotheses.

### Clear communication — **Good or Very Good**

The document is well-structured and logically organized, facilitating smooth navigation through complex topics. It effectively communicates the technical details and outcomes despite the inherent complexity.

*Reflect on own research topic and chosen methodology from various perspectives, such as sustainability, international context, and ethical implications.*

### Reflection — **Excellent**

The Societal Reflection chapter provides a nuanced and well-considered analysis of societal impacts from multiple perspectives, including sustainability, international applicability, and ethical considerations of AI-generated research content.

*Scientific integrity and ethical conduct.*

### Scientific integrity — **Sufficient**

While the document provides transparent data processing and reports limitations, the exclusive reliance on simulated results due to technical issues raises concerns about the real-world reproducibility of the results.

### Ethical conduct — **Excellent**

The research explicitly addresses ethical implications of AI-driven experimentation, demonstrating a profound reflection on the trust and transparency issues that arise from fully autonomous research processes.

## Not Applicable

The following criteria assess a *human* student's conduct over the course of a multi-month project (deadlines, motivation, how they respond to supervisor feedback). There is no comparable process to observe for a document produced by a single autonomous pipeline run, so these are intentionally left unscored rather than assigning a level with no basis.

### Organisation and time management

Dit criterium beoordeelt of een MENSELIJKE student deadlines/afspraken nakomt over de duur van een project van meerdere maanden. Een gegenereerde thesis is het product van één autonome pipeline-run zonder tijdlijn of afspraken om te observeren -- er is hier niets zinvols over te zeggen op basis van het document alleen.

### Attitude

Dit criterium beoordeelt de motivatie/het initiatief van een MENSELIJKE student. Een autonoom systeem heeft geen 'attitude' in de bedoelde zin -- dit is niet zinvol af te leiden uit het gegenereerde document.

### Handling feedback

Dit criterium beoordeelt hoe een MENSELIJKE student reageert op feedback van promotoren/mentoren over de duur van een project. Een autonoom gegenereerde thesis kent geen promotor-feedbackmomenten binnen de pipeline zelf om te beoordelen.

### Critical view of one's own performance

Dit criterium beoordeelt persoonlijke groei/zelfinzicht van een MENSELIJKE student over de duur van een project. Niet zinvol toe te kennen aan een autonoom systeem op basis van één gegenereerd document.
