# ---------------------------------------------------------
# De OFFICIËLE beoordelingsrubric voor de masterproef (Faculteit Ingenieurs-
# wetenschappen en Architectuur, UGent -- "Rubric for the assessment of the
# master's dissertation", aangeleverd door de student op 8 september 2026).
#
# Letterlijk overgenomen (geen parafrase) zodat de grading-agent tegen de ECHTE
# criteria beoordeelt, niet tegen een benadering ervan -- zelfde grondings-
# principe als overal elders in dit project (bv. hoe de literatuurstudie
# uitsluitend uit de gegeven paper-extracties mag putten).
#
# BELANGRIJK: een deel van deze criteria beoordeelt het GEDRAG van een
# MENSELIJKE student over de duur van een project (deadlines nakomen,
# motivatie, hoe die reageert op feedback van een promotor). Een gegenereerde
# thesis is het product van één autonome pipeline-run, zonder mens, zonder
# tijdlijn, zonder promotor-feedbackmomenten -- dus die criteria kunnen NIET
# zinvol beoordeeld worden door enkel het document te lezen. Ze worden
# expliciet als "applicable": False gemarkeerd i.p.v. dat de grading-agent een
# score verzint waar geen basis voor is (zie grade_thesis.py).
# ---------------------------------------------------------

RUBRIC = [
    {
        "key": "research",
        "group": "Independently search for relevant and up-to-date information and critically process it.",
        "criterion": "Research",
        "applicable": True,
        "levels": {
            "Excellent": "Very thorough. The material provided by the student includes nearly all relevant and recent sources.",
            "Good or Very Good": "Thorough coverage, with only minor gaps. The student mostly provides material that is relevant and up-to-date.",
            "Sufficient": "Basic coverage. The student provides limited material that is mostly relevant and up-to-date.",
            "Insufficient or Weak": "Limited coverage (e.g., outdated, irrelevant, too narrow), with some important areas missing. The student is unable to independently gather material.",
        },
    },
    {
        "key": "critical_processing",
        "group": "Independently search for relevant and up-to-date information and critically process it.",
        "criterion": "Processing and critical analysis",
        "applicable": True,
        "levels": {
            "Excellent": "High-level critical analysis and comparison of results. Sources are integrated into a convincing narrative.",
            "Good or Very Good": "Thorough critical analysis with a functional comparison of results from the literature. Sources are integrated into a coherent narrative.",
            "Sufficient": "Basic level of critical analysis. Limited comparison of results from the literature.",
            "Insufficient or Weak": "Limited to no critical analysis, primarily descriptive. A comparison of results from the literature is missing or inadequate.",
        },
    },
    {
        "key": "problem_insight",
        "group": "Formulate a research question, starting from a technical-scientific problem within the own engineering discipline.",
        "criterion": "Insight into the problem statement",
        "applicable": True,
        "levels": {
            "Excellent": "The student situates the problem statement within the state of the art of the research field. The analysis of the problem statement is nuanced and detailed.",
            "Good or Very Good": "The student positions the problem statement within the research field. The analysis of the problem statement is thorough.",
            "Sufficient": "The student somewhat relates the problem statement to the research field. The analysis of the problem statement is correct but superficial.",
            "Insufficient or Weak": "The student fails to position the problem statement within the research field.",
        },
    },
    {
        "key": "research_question",
        "group": "Formulate a research question, starting from a technical-scientific problem within the own engineering discipline.",
        "criterion": "Formulation of the research question",
        "applicable": True,
        "levels": {
            "Excellent": "The work contains a clear research question as a result of independent and convincing reflection on the problem statement.",
            "Good or Very Good": "The work contains a clear research question as a result of extensive reflection on the problem statement.",
            "Sufficient": "The work contains a concise research question as a result of limited reflection on the problem statement.",
            "Insufficient or Weak": "The work lacks a clear research question. The connection to the problem statement was not or insufficiently explored or reinforced.",
        },
    },
    {
        "key": "organizational_skills",
        "group": "Apply a creative and/or innovative, appropriate solution methodology.",
        "criterion": "Organizational skills and application",
        "applicable": True,
        "note_for_ai_context": (
            "Voor een AUTONOOM systeem: beoordeel dit op basis van de PIPELINE zelf, niet van "
            "een menselijke werkstijl -- bv. hoeveel validatie-/kwaliteitsrondes nodig waren "
            "(minder rondes = systematischer, precieze uitkomsten meteen), en of de code-generatie "
            "zich zichtbaar aanpaste aan onverwachte fouten (het foutherstelmechanisme)."
        ),
        "levels": {
            "Excellent": "The solution methodology is solid and proactive, and it is aligned with the obtained results. The student works systematically, leading to accurate and precise outcomes. The student adapts smoothly to unforeseen circumstances.",
            "Good or Very Good": "The solution methodology is solid, and the student works systematically, resulting in accurate and precise outcomes. The student makes adjustments as needed.",
            "Sufficient": "The solution methodology is realistic, and the student works somewhat organized, resulting in useful outcomes. The student shows sufficient flexibility to adapt to changes.",
            "Insufficient or Weak": "The solution methodology is inadequately developed or absent. The student works carelessly, chaotically, and unprepared, resulting in few useful outcomes. The student fails to adequately adjust the methodology or anticipate unforeseen circumstances.",
        },
    },
    {
        "key": "methodology_quality",
        "group": "Apply a creative and/or innovative, appropriate solution methodology.",
        "criterion": "Quality of the methodology",
        "applicable": True,
        "levels": {
            "Excellent": "The student creatively and critically adjusts the standard solution methodologies within the field.",
            "Good or Very Good": "The student consistently adapts the standard solution methodologies within the field to the given problem statement.",
            "Sufficient": "The student restricts themselves to the standard solution methodologies.",
            "Insufficient or Weak": "The student makes errors against the standard solution methodologies within the field.",
        },
    },
    {
        "key": "applying_knowledge",
        "group": "Integratively apply advanced knowledge of the own engineering discipline to the given problem.",
        "criterion": "Applying knowledge",
        "applicable": True,
        "levels": {
            "Excellent": "The student combines advanced knowledge within the discipline and applies it convincingly to the problem statement.",
            "Good or Very Good": "The student has a high level of mastery in the discipline and effectively applies relevant knowledge to the problem statement.",
            "Sufficient": "The student has a sufficient grasp of the discipline. Application of relevant knowledge to the problem statement is limited.",
            "Insufficient or Weak": "The student has an insufficient grasp of the discipline and fails to adequately apply relevant knowledge to the problem statement.",
        },
    },
    {
        "key": "implementation",
        "group": "Integratively apply advanced knowledge of the own engineering discipline to the given problem.",
        "criterion": "Implementation",
        "applicable": True,
        "note_for_ai_context": (
            "Baseer dit op de effectief uitgevoerde code (Appendix A) + de trouw-aan-specificatie-"
            "beoordeling en het aantal benodigde herstel-/kwaliteitspogingen -- 'getest' betekent hier "
            "of de code effectief zonder crash uitvoerde EN de juiste output opleverde."
        ),
        "levels": {
            "Excellent": "The implementation is highly efficient and has been thoroughly tested.",
            "Good or Very Good": "The implementation functions properly and has been adequately tested.",
            "Sufficient": "The implementation just meets the expectations and was tested to a limited extent.",
            "Insufficient or Weak": "The implementation does not meet expectations, and it lacks proper testing.",
        },
    },
    {
        "key": "conceptual_thinking",
        "group": "Problem-solving thinking under uncertain and/or conflicting conditions, with attention to the appropriate level of abstraction.",
        "criterion": "Conceptual problem-solving thinking",
        "applicable": True,
        "levels": {
            "Excellent": "The student spontaneously and fluently reasons at different levels of abstraction when searching for solutions and developing a methodology.",
            "Good or Very Good": "The student incorporates an appropriate level of abstraction when developing the methodology and occasionally seeks this out when searching for solutions.",
            "Sufficient": "The student only explores an appropriate level of abstraction when developing the methodology.",
            "Insufficient or Weak": "The student fails to sufficiently identify the appropriate level of abstraction when developing a methodology or searching for solutions.",
        },
    },
    {
        "key": "dealing_with_uncertainty",
        "group": "Problem-solving thinking under uncertain and/or conflicting conditions, with attention to the appropriate level of abstraction.",
        "criterion": "Dealing with uncertainty",
        "applicable": True,
        "levels": {
            "Excellent": "The student integrates uncertainties and/or conflicting conditions in a comprehensive and creative way and develops corresponding solution strategies in an excellent manner.",
            "Good or Very Good": "The student captures the uncertainties and/or conflicting conditions and provides a solid development of corresponding solution strategies.",
            "Sufficient": "The student minimally integrates uncertainty and/or conflicting conditions and, with support, achieves partial development of solution strategies.",
            "Insufficient or Weak": "The student overlooks uncertainties and conflicting conditions and fails to sufficiently connect them to a corresponding solution strategy.",
        },
    },
    {
        "key": "justifying_choices",
        "group": "Critically interpret and validate own results, write them down, summarize them, and clearly communicate them orally in English while substantiating the decisions made.",
        "criterion": "Justifying the choices made",
        "applicable": True,
        "levels": {
            "Excellent": "The student supports the choices made with excellent reasoning and provides a high-level, clear, relevant, and persuasive argumentation.",
            "Good or Very Good": "The student's reasoning is generally clear and supported by relevant and clear arguments.",
            "Sufficient": "The student supports the choices made to a sufficient extent. The argumentation is open to improvement.",
            "Insufficient or Weak": "The justification of reasoning is insufficiently consistent or too superficial, and the argumentation lacks persuasiveness.",
        },
    },
    {
        "key": "critical_analysis",
        "group": "Critically interpret and validate own results, write them down, summarize them, and clearly communicate them orally in English while substantiating the decisions made.",
        "criterion": "Critical analysis",
        "applicable": True,
        "note_for_ai_context": (
            "Dit is precies waar de interpretatie-agent (fidelity_to_specification, "
            "confidence_caveat, limitations) al expliciet voor ontworpen is -- gebruik die "
            "gegevens als primair bewijsmateriaal."
        ),
        "levels": {
            "Excellent": "In processing and validating their own results, the student consistently demonstrates a critical mindset and always keeps the research question as the ultimate goal in mind.",
            "Good or Very Good": "The student reflects appropriately on their own results and provides an accurate validation.",
            "Sufficient": "The student restricts themselves to a basic level of critical reflection on their own results. Similarly, only limited steps are taken regarding validation.",
            "Insufficient or Weak": "The student reflects insufficiently on their own results and overlooks any form of validation.",
        },
    },
    {
        "key": "clear_communication",
        "group": "Critically interpret and validate own results, write them down, summarize them, and clearly communicate them orally in English while substantiating the decisions made.",
        "criterion": "Clear communication",
        "applicable": True,
        "note_for_ai_context": (
            "Enkel de GESCHREVEN communicatie is beoordeelbaar hier -- de rubric vermeldt ook "
            "'oraal', maar er is geen mondelinge verdediging bij een autonoom gegenereerde thesis. "
            "Beoordeel dus enkel de schriftelijke helderheid/structuur."
        ),
        "levels": {
            "Excellent": "The student communicates very clearly and with great attention to structure and detail. The communication is smooth, well-organized, and logically coherent.",
            "Good or Very Good": "The student communicates clearly, with attention to detail and logical structure.",
            "Sufficient": "The student communicates sufficiently clearly, but the communication sometimes lacks precision and logical structure.",
            "Insufficient or Weak": "The student communicates unclearly and struggles to convey ideas. The communication is not logically structured and lacks cohesion.",
        },
    },
    {
        "key": "organisation_time_management",
        "group": "Work and collaborate in a professional manner.",
        "criterion": "Organisation and time management",
        "applicable": False,
        "na_reason": (
            "Dit criterium beoordeelt of een MENSELIJKE student deadlines/afspraken nakomt over "
            "de duur van een project van meerdere maanden. Een gegenereerde thesis is het product "
            "van één autonome pipeline-run zonder tijdlijn of afspraken om te observeren -- er is "
            "hier niets zinvols over te zeggen op basis van het document alleen."
        ),
        "levels": {
            "Excellent": "The student is always punctual in meeting commitments and consistently meets all deadlines. The reporting is complete and functional.",
            "Good or Very Good": "The student adheres to commitments and never misses deadlines without a valid reason. The reporting is relevant and well-developed.",
            "Sufficient": "The student sometimes fails to meet commitments and occasionally misses deadlines without a valid reason. The reporting is limited.",
            "Insufficient or Weak": "The student regularly fails to meet commitments and often misses deadlines without a valid reason. The reporting is minimal.",
        },
    },
    {
        "key": "attitude",
        "group": "Work and collaborate in a professional manner.",
        "criterion": "Attitude",
        "applicable": False,
        "na_reason": (
            "Dit criterium beoordeelt de motivatie/het initiatief van een MENSELIJKE student. Een "
            "autonoom systeem heeft geen 'attitude' in de bedoelde zin -- dit is niet zinvol af te "
            "leiden uit het gegenereerde document."
        ),
        "levels": {
            "Excellent": "The student is highly motivated, works carefully, and respects the work environment. The student works independently, shows initiative, and takes on the role of 'project owner.'",
            "Good or Very Good": "The student is motivated and takes initiative. The student utilizes the coaching from mentors and thus becomes more independent. The student always considers the work environment.",
            "Sufficient": "The student is motivated but takes little initiative. Coaching from mentors is used only minimally to make progress. There is adequate respect for the work environment.",
            "Insufficient or Weak": "The student shows little to no motivation or initiative. The student works carelessly, does at most what the mentors ask, and pays little or no attention to the work environment.",
        },
    },
    {
        "key": "reflection",
        "group": "Reflect on own research topic and chosen methodology from various perspectives, such as sustainability, international context, and ethical implications.",
        "criterion": "Reflection",
        "applicable": True,
        "note_for_ai_context": (
            "Sinds 9 september 2026 genereert de pipeline een apart 'Societal Reflection'-"
            "hoofdstuk (na Conclusion, vóór References -- zie thesis_writing/write_thesis_"
            "chapters.py), specifiek gegrond in het onderwerp en de effectieve bevindingen, "
            "dat duurzaamheid, internationale context, EN de ethische implicaties van volledig "
            "autonoom AI-gegenereerd onderzoek behandelt. Beoordeel dit hoofdstuk zoals elk "
            "ander criterium op zijn ECHTE inhoudelijke kwaliteit: is de reflectie specifiek en "
            "kritisch, of oppervlakkig/generiek boilerplate dat op elk onderzoek zou passen? "
            "Ontbreekt dit hoofdstuk toch in het gegeven document (bv. een oudere run van vóór "
            "9 september 2026), beoordeel dat dan eerlijk als 'Insufficient or Weak' en vermeld "
            "expliciet dat het een ONTBREKEND onderdeel is."
        ),
        "levels": {
            "Excellent": "The reflection is critically constructed and connects the work insightfully with one or more societal perspectives. It demonstrates a deep analysis and includes suggestions for improvement.",
            "Good or Very Good": "The reflection is well-structured, considers the work from one or more societal perspectives, and demonstrates a thorough analysis.",
            "Sufficient": "The reflection is structured and addresses one or more societal perspectives from a limited analysis.",
            "Insufficient or Weak": "The reflection is inadequately structured and too superficial. Societal challenges are barely related to the underlying problem statement or methodology.",
        },
    },
    {
        "key": "handling_feedback",
        "group": "Critically reflect on own thinking and actions, and handle feedback and the limits of the own competencies in a conscious and responsible manner.",
        "criterion": "Handling feedback",
        "applicable": False,
        "na_reason": (
            "Dit criterium beoordeelt hoe een MENSELIJKE student reageert op feedback van "
            "promotoren/mentoren over de duur van een project. Een autonoom gegenereerde thesis "
            "kent geen promotor-feedbackmomenten binnen de pipeline zelf om te beoordelen."
        ),
        "levels": {
            "Excellent": "The student responds constructively to feedback and implements suggestions for improvement very effectively and accurately.",
            "Good or Very Good": "The student responds well to feedback and implements most suggestions for improvement.",
            "Sufficient": "The student generally responds well to feedback and shows limited improvement in processing it.",
            "Insufficient or Weak": "The student shows little to no willingness to accept or use feedback.",
        },
    },
    {
        "key": "self_reflection_performance",
        "group": "Critically reflect on own thinking and actions, and handle feedback and the limits of the own competencies in a conscious and responsible manner.",
        "criterion": "Critical view of one's own performance",
        "applicable": False,
        "na_reason": (
            "Dit criterium beoordeelt persoonlijke groei/zelfinzicht van een MENSELIJKE student "
            "over de duur van een project. Niet zinvol toe te kennen aan een autonoom systeem op "
            "basis van één gegenereerd document."
        ),
        "levels": {
            "Excellent": "The student possesses excellent self-reflection, evaluates their own performance deeply, and links this to effective strategies for personal and professional growth.",
            "Good or Very Good": "The student has good self-reflection. Recognition of personal limitations and mistakes leads to active engagement in improvement.",
            "Sufficient": "The student has reasonable self-reflection and insight into personal limitations or mistakes. There is a willingness to improve.",
            "Insufficient or Weak": "The student has minimal self-reflection and finds it difficult to acknowledge personal limitations or mistakes.",
        },
    },
    {
        "key": "scientific_integrity",
        "group": "Scientific integrity and ethical conduct.",
        "criterion": "Scientific integrity",
        "applicable": True,
        "note_for_ai_context": (
            "Dit criterium sluit rechtstreeks aan bij de grondingsfilosofie van dit hele project "
            "(hallucinatiechecks, publicatiestatus-verificatie, letterlijke code+data in de "
            "appendices, expliciete beperkingen). Beoordeel dit concreet op basis van wat het "
            "document daadwerkelijk toont, niet op de intentie van het systeem."
        ),
        "levels": {
            "Excellent": "The student provides spontaneous and consistent evidence of transparency and accountability in all aspects of the research. The student references correctly and provides good and transparent data processing with a view to the reproducibility of results.",
            "Good or Very Good": "The student references correctly, pays adequate attention to the proper processing of data, and ensures the verifiability of results.",
            "Sufficient": "(Niet apart gedefinieerd in de brondocument-tabel -- de tabel bevat enkel een tekst voor Insufficient or Weak na Good or Very Good. Gebruik voor 'Sufficient' je eigen oordeel, tussen de Good/Very Good- en Insufficient-omschrijving in.)",
            "Insufficient or Weak": "The student pays insufficient attention to the correct processing of data, and crucial elements are missing to verify the originality of the results.",
        },
    },
    {
        "key": "ethical_conduct",
        "group": "Scientific integrity and ethical conduct.",
        "criterion": "Ethical conduct",
        "applicable": True,
        "note_for_ai_context": (
            "Voor de meeste CS-onderwerpen (algoritmes, datastructuren) is dit vaak simpelweg niet "
            "problematisch -- zeg dat dan ook expliciet i.p.v. een hoog niveau te claimen zonder "
            "bewijs. Wees wel alert bij onderwerpen die aanvals-/beveiligingstools betreffen."
        ),
        "levels": {
            "Excellent": "The student spontaneously demonstrates ethical considerations.",
            "Good or Very Good": "The student is attentive to ethical considerations and adheres to ethical guidelines.",
            "Sufficient": "The student takes ethical considerations to heart and adheres to ethical guidelines.",
            "Insufficient or Weak": "The student has insufficient regard for ethical considerations or guidelines.",
        },
    },
]

VALID_LEVELS = ("Excellent", "Good or Very Good", "Sufficient", "Insufficient or Weak")

APPLICABLE_KEYS = [c["key"] for c in RUBRIC if c["applicable"]]
NOT_APPLICABLE_KEYS = [c["key"] for c in RUBRIC if not c["applicable"]]
