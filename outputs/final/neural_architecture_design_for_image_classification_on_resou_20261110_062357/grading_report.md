# Grading Report — neural architecture design for image classification on resource-constrained microcontrollers

*Assessed by an AI agent against the official UGent rubric for the master's dissertation (Faculty of Engineering and Architecture). This assesses the autonomously generated document itself — see the "Not applicable" section below for criteria that assess human conduct and could not be judged from the document alone.*

## Summary

The thesis demonstrates strong coverage of relevant literature and provides a sound investigation into optimizing neural architectures on microcontrollers. While it successfully adapts experimental design based on prior findings, the lack of direct microcontroller testing and omission of an initially planned NAS component somewhat limit its methodological depth. The communication is clear, and ethical considerations are adequately addressed, although justifications for some methodological choices could be more detailed.

*A second, independent pass reviewed this assessment for inconsistency (the same underlying fact framed as a weakness in one criterion and a strength in another) and unwarranted leniency, and adjusted the following:*
- Research Question downgraded from 'Excellent' to 'Good or Very Good' due to lack of direct microcontroller testing, which limits methodological depth.

## Notable Gaps

- Absence of direct NAS experimental implementation despite initial plans
- No on-device measurement of latency, RAM, or energy, despite their relevance to the research focus

## Assessed Criteria

*Independently search for relevant and up-to-date information and critically process it.*

### Research — **Good or Very Good**

The thesis provides thorough coverage of relevant literature, including recent advances in NAS and efficient neural architectures. However, the omission of experimental application of NAS methods, as mentioned, leaves a minor gap.

### Processing and critical analysis — **Good or Very Good**

The literature is integrated into a coherent narrative, and experiments are discussed in the context of existing studies. However, there is a lack of deep critical comparison, particularly in the section on NAS.

*Formulate a research question, starting from a technical-scientific problem within the own engineering discipline.*

### Insight into the problem statement — **Good or Very Good**

The problem statement is well positioned within the research field, and the analysis is thorough, especially regarding the engineering challenges on constrained devices.

### Formulation of the research question — **Excellent**

The research question is clear and results from independent reflection on the problem statement. It guides the entirety of the thesis effectively.

*Apply a creative and/or innovative, appropriate solution methodology.*

### Organizational skills and application — **Sufficient**

Although the design stages required no validation rounds, the need for multiple quality rounds indicates some initial methodological weaknesses.

### Quality of the methodology — **Good or Very Good**

Standard methodologies were adapted to explore the balance between model size and accuracy through pruning strength, achieving a high level of insight.

*Integratively apply advanced knowledge of the own engineering discipline to the given problem.*

### Applying knowledge — **Good or Very Good**

The thesis shows a high level of mastery in applying knowledge of architecture pruning, accuracy, and computational trade-offs relevant to microcontroller constraints.

### Implementation — **Sufficient**

The implementation met the expectations, but two quality rounds were needed to ensure fidelity, indicating limitations in initial outputs.

*Problem-solving thinking under uncertain and/or conflicting conditions, with attention to the appropriate level of abstraction.*

### Conceptual problem-solving thinking — **Good or Very Good**

The thesis shows appropriate abstraction levels when designing each experiment, using insights iteratively to adapt the research direction.

### Dealing with uncertainty — **Sufficient**

Uncertainties in results were acknowledged, but the strategies for directly measuring on-device metrics remained underexplored.

*Critically interpret and validate own results, write them down, summarize them, and clearly communicate them orally in English while substantiating the decisions made.*

### Justifying the choices made — **Sufficient**

The reasoning behind some experimental decisions is adequately explained, yet some choices, like dataset adjustments, could have been better justified.

### Critical analysis — **Good or Very Good**

The focus on fidelity to specification and acknowledgment of limitations indicates an appropriate level of reflection on results.

### Clear communication — **Good or Very Good**

The thesis is well-organized, coherent, and communicates complex concepts clearly, albeit with some minor structural lapses.

*Reflect on own research topic and chosen methodology from various perspectives, such as sustainability, international context, and ethical implications.*

### Reflection — **Good or Very Good**

The reflection on sustainability, ethics, and global context is thorough and well-structured, although some sections are somewhat general.

*Scientific integrity and ethical conduct.*

### Scientific integrity — **Good or Very Good**

The research document shows attention to scientific integrity, with clear references and transparency in the experimental setup.

### Ethical conduct — **Good or Very Good**

Adherence to ethical standards is evident, with appropriate considerations for dataset usage and methodological transparency.

## Not Applicable

The following criteria assess a *human* student's conduct over the course of a multi-month project (deadlines, motivation, how they respond to supervisor feedback). There is no comparable process to observe for a document produced by a single autonomous pipeline run, so these are intentionally left unscored rather than assigning a level with no basis.

### Organisation and time management

A generated thesis operates independently of deadlines and time management concerns applicable to human students.

### Attitude

As an autonomously generated document, it does not display the attitude characteristic of human students in terms of motivation or initiative.

### Handling feedback

No feedback cycle as typical between a student and mentor is present within the scope of generation.

### Critical view of one's own performance

Self-reflection is not applicable to a process-driven automated system which lacks personal growth considerations.
