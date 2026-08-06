# Large Language Models for Scientific Research: Een Literatuurstudie

De toepassing en evaluatie van large language models (LLMs) binnen de wetenschappelijke onderzoekscontext is een onderwerp dat recent veel aandacht heeft gekregen. Deze literatuurstudie bekijkt de verschillende benaderingen van onderzoek naar LLMs, met een speciale focus op hun capaciteiten, beperkingen en de beoogde innovaties. Uit vijf papers vallen enkele centrale thema's op: de ontwikkeling van benchmarks om LLMs te evalueren, de praktische toepassing binnen onderzoeksprocessen, en de uitdagingen met betrekking tot generalisatie en betrouwbaarheid van modellen.

## Benchmarks en Evaluatie

Een belangrijke bijdrage aan de evaluatie van LLMs uit de literatuur komt van (Sun et al., 2023) met de introductie van SciEval, een benchmark gericht op verschillende dimensies van wetenschappelijke capaciteiten. Deze benchmark is ontworpen om objectieve én subjectieve evaluaties te bieden, een kritische verbetering aangezien veel bestaande benchmarks lijden onder datalekken en voornamelijk objectieve vragen omvatten. Het gebruik van Bloom's taxonomie als basis voor het ontwerp van SciEval is innovatief en biedt "een uitgebreide en multi-disciplinaire" aanpak om LLMs te meten. Daarentegen is de precisie van LLMs op dynamische data, zoals fysica, nog niet robuust. Een vergelijkbare maar breder gefocuste benchmarking initiatie wordt gezien in (Zou et al., 2025), die FML-bench voorstellen ter evaluatie van machine learning agents gericht op engineering en prestatieproblemen, gericht op bredere toepassing binnen ML-gerelateerd onderzoek.

## Toepassing binnen Wetenschappelijk Onderzoek

Het potentieel van LLMs om de wetenschappelijke praktijk rechtstreeks te veranderen wordt verkend in (Luo et al., 2025). Dit paper bestudeert de integratie van LLMs in vier belangrijkste fasen van onderzoek en benadrukt hun transformerende karakter. Deze modellen helpen bij hypotheseontdekking, experimentplanning, wetenschappelijk schrijven en zelfs peer review. Hieruit blijkt dat hoewel LLMs significante vooruitgang hebben geboekt in bijvoorbeeld het genereren van nieuwe hypotheses en geautomatiseerde gegevensanalyse, menselijke evaluatie nog steeds betrouwbaarder is voor experimenten die robuustheid in de laboratoriumomgeving vereisen.

In lijn hiermee, maar met een focus op autonomie, presenteert (Boiko et al., 2023) een intelligent agentensysteem. Dit systeem gebruikt LLMs voor het autonoom uitvoeren van experimenten, zoals de synthese van chemische stoffen, met onderscheidende uitdagingen in naleving van veiligheidsprotocollen en risicobeheer voor potentieel gevaarlijk onderzoek.

## Uitdagingen van Generieke Samenvattingen

Een terugkerend thema is het probleem van overgeneralisatie in LLM-samenvattingen, zoals onderzocht door (Peters et al., 2025). Uit hun analyse blijkt dat samenvattingen door LLMs vaker tot onnauwkeurige interpretaties leiden dan die opgesteld door mensen, wat belangrijk kan zijn voor beleids- en praktijkimplicaties, vooral in de medische wetenschap. De neiging tot overgeneralisatie is zo hoog dat ze in "26-73% van de gevallen" voorkomt en zelfs vaker in nieuwere modelversies. Dit weerspiegelt een kritische beperking in de gebruikte modellen en een aandachtsgebied voor toekomstige verbetering.

## Synthese en Toekomstige Richtingen

De hier besproken literatuur schetst een genuanceerd beeld van de huidige staat en het potentieel van LLMs in de wetenschappelijke context. Enerzijds bieden benchmarks zoals SciEval en FML-bench essentiële kaders om de prestaties van LLMs nauwkeurig te evalueren. Aan de andere kant toont de feitelijke toepassing in het onderzoek waardevolle kansen, terwijl het compromis tussen autonomie van LLMs en menselijke tussenkomst een balans blijft vereisen. Belangrijke hiaten, zoals de verbetering van dynamische vraagcapaciteiten en het verminderen van overgeneralisatie in samenvattingen, blijven open en bieden richting voor toekomstig onderzoek. Er is duidelijk behoefte aan verdere ontwikkeling van modellen en aanvullende veiligheidsmaatregelen wanneer LLMs in onderzoekstoepassingen worden gebruikt.

## Referenties

- Liangtai Sun, Yang Han, Zihan Zhao, Da Ma, Zhennan Shen, Baocai Chen, Lu Chen, Kai Yu (2023). *SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research*. http://arxiv.org/abs/2308.13149v2
- Ziming Luo, Zonglin Yang, Zexin Xu, Wei Yang, Xinya Du (2025). *LLM4SR: A Survey on Large Language Models for Scientific Research*. http://arxiv.org/abs/2501.04306v1
- Daniil A. Boiko, Robert MacKnight, Gabe Gomes (2023). *Emergent autonomous scientific research capabilities of large language models*. http://arxiv.org/abs/2304.05332v1
- Uwe Peters, Benjamin Chin-Yee (2025). *Generalization Bias in Large Language Model Summarization of Scientific Research*. http://arxiv.org/abs/2504.00025v1
- Qiran Zou, Hou Hei Lam, Wenhao Zhao, Yiming Tang, Tingting Chen, Samson Yu, Tianyi Zhang, Chang Liu, Xiangyang Ji, Dianbo Liu (2025). *FML-bench: Benchmarking Machine Learning Agents for Scientific Research*. http://arxiv.org/abs/2510.10472v2
