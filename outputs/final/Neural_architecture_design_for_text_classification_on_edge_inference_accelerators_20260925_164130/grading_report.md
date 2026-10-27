# Grading Report — Neural architecture design for text classification on edge inference accelerators

*Assessed by an AI agent against the official UGent rubric for the master's dissertation (Faculty of Engineering and Architecture). This assesses the autonomously generated document itself — see the "Not applicable" section below for criteria that assess human conduct and could not be judged from the document alone.*

## Summary

This research demonstrates a solid exploration of neural architecture design strategies for text classification on edge inference accelerators. The document is strong in its critical processing and communication of complex methodologies, particularly in addressing the advantages of DDNAS over traditional NAS. However, the incomplete execution of Experiment 2 and the reliance on simulated environments highlight areas for improvement and necessitate further real-world validation. The autonomous research execution showcases potential yet requires refinement in handling practical challenges.

*A second, independent pass reviewed this assessment for inconsistency (the same underlying fact framed as a weakness in one criterion and a strength in another) and unwarranted leniency, and adjusted the following:*
- Clear communication lowered to 'Good or Very Good': The document's communication about failures in Experiment 2 lacks critical detail needed for excellence.

## Notable Gaps

- Technical execution of Experiment 2 failed, leaving collaborative caching (CoCa) analysis incomplete.

## Assessed Criteria

*Independently search for relevant and up-to-date information and critically process it.*

### Research — **Good or Very Good**

The document provides thorough source coverage in the literature review, exploring various methodologies specific to neural architecture design for edge inference accelerators. It addresses relevant and recent sources, identifying challenges and advancements in the field.

### Processing and critical analysis — **Good or Very Good**

The document demonstrates critical analysis and comparison, particularly in understanding the trade-offs between different design strategies (e.g., DDNAS vs. traditional NAS). Sources are integrated into a coherent narrative, showcasing the impact of these approaches on efficiency and accuracy.

*Formulate a research question, starting from a technical-scientific problem within the own engineering discipline.*

### Insight into the problem statement — **Good or Very Good**

The problem statement is well-positioned within the research field, and the analysis reflects a thorough understanding of current demands and challenges in edge inference accelerators for text classification.

### Formulation of the research question — **Good or Very Good**

The research question is clear and emerges from extensive reflection on the problem statement. It drives the exploration of neural architecture design strategies within the context of efficiency and accuracy.

*Apply a creative and/or innovative, appropriate solution methodology.*

### Organizational skills and application — **Sufficient**

The methodology was realistic, but the execution required multiple quality rounds for two of the three experiments, indicative of systematic issues. The document adapts to unforeseen circumstances, albeit with some difficulty.

### Quality of the methodology — **Good or Very Good**

The methodology adapts standard solutions, such as DDNAS, creatively within the context of edge inference accelerators, addressing complex challenges in neural architecture search.

*Integratively apply advanced knowledge of the own engineering discipline to the given problem.*

### Applying knowledge — **Good or Very Good**

The document applies advanced knowledge in neural architecture design effectively to text classification tasks on edge devices, combining techniques like NAS and caching mechanisms.

### Implementation — **Sufficient**

The implementation meets expectations, but required multiple attempts to achieve the desired outcomes, indicating limited immediate efficiency. Testing was adequate but highlighted challenges with specific methodologies (CoCa).

*Problem-solving thinking under uncertain and/or conflicting conditions, with attention to the appropriate level of abstraction.*

### Conceptual problem-solving thinking — **Good or Very Good**

The document applies appropriate abstraction levels when developing methodologies like DDNAS and intends to explore complex caching solutions, though successfully integrating CoCa proved challenging.

### Dealing with uncertainty — **Sufficient**

The document minimally integrates uncertainty, encountering issues with Experiment 2, particularly ONNX compatibility problems, and achieving only partial development of solution strategies.

*Critically interpret and validate own results, write them down, summarize them, and clearly communicate them orally in English while substantiating the decisions made.*

### Justifying the choices made — **Sufficient**

The document provides sufficient reasoning for methodological choices, but at times lacks depth in argumentation, particularly regarding the limitations faced in Experiment 2.

### Critical analysis — **Good or Very Good**

The document reflects appropriately on its results, acknowledging the limitations in efficiency despite achieving accuracy improvements with DDNAS. Validation is accurately addressed where applicable.

### Clear communication — **Good or Very Good**

The document communicates very clearly and coherently, with great attention to structure and detail. However, the clear communication about challenges, particularly around Experiment 2, could have been more critically detailed.

*Reflect on own research topic and chosen methodology from various perspectives, such as sustainability, international context, and ethical implications.*

### Reflection — **Good or Very Good**

The societal reflection is well-structured and considers multiple perspectives including sustainability, international context, and ethical implications, demonstrating thorough analysis specific to the research context.

*Scientific integrity and ethical conduct.*

### Scientific integrity — **Good or Very Good**

The document references correctly, shows adequate attention to data processing, and ensures verifiability of results with details like the raw data and experiment code in the appendices.

### Ethical conduct — **Good or Very Good**

The document is attentive to ethical considerations, particularly the autonomous nature of the research, and adheres to ethical guidelines relevant to AI-driven studies.

## Not Applicable

The following criteria assess a *human* student's conduct over the course of a multi-month project (deadlines, motivation, how they respond to supervisor feedback). There is no comparable process to observe for a document produced by a single autonomous pipeline run, so these are intentionally left unscored rather than assigning a level with no basis.

### Organisation and time management

This criterion evaluates a human student's adherence to deadlines/agreements over a long-term project. A generated thesis is the product of a single autonomous pipeline run without observable timelines or agreements.

### Attitude

This criterion evaluates the motivation/initiative of a human student. An autonomous system does not possess 'attitude' as intended, and this cannot be meaningfully inferred from the document.

### Handling feedback

This criterion evaluates how a human student responds to feedback from supervisors/mentors over the course of a project. An autonomously generated thesis does not have moments of supervisor feedback within the pipeline to evaluate.

### Critical view of one's own performance

This criterion evaluates a human student's personal growth/insight over the duration of a project. This is not meaningfully applicable to an autonomous system based on a single generated document.
