# Hallucination Detection in Large Language Models

Hallucinatie-detectie in grote taalmodellen (LLMs) is een cruciaal en steeds belangrijker wordend onderzoeksgebied, essentieel voor de betrouwbaarheid en nauwkeurigheid van gegenereerde inhoud in zowel tekst als code. Dit hoofdstuk biedt een uitgebreide literatuurstudie bestaande uit vijf subsecties. We beginnen met het definiëren van hallucinaties in grote taalmodellen, gevolgd door een bespreking van methoden om deze hallucinaties te detecteren. Daarna wordt ingegaan op evaluatiemetrieken, gevolgd door technieken voor het mitigeren van hallucinaties. Tot slot, wordt de invloed van data op het ontstaan van hallucinaties besproken. Elk van deze subsecties biedt unieke perspectieven en inzichten in de complexe uitdagingen en oplossingen die centraal staan in dit onderzoeksveld.

## Defining Hallucinations in Language Models

De detectie en definitie van hallucinaties binnen grote taalmodellen is een groeiend onderzoeksgebied dat beoogt de betrouwbaarheid van door LLMs gegenereerde inhoud te verbeteren, waaronder code en tekst. In het werk van Agarwal et al. (2024) wordt specifiek de problematiek van hallucinaties in door LLMs gegenereerde code behandeld. Zij definiëren hallucinaties als code die plausibel oogt maar feitelijk onjuist is, wat bijzonder problematisch is in industriële toepassingen. Deze studie biedt een uitgebreide taxonomie van code-hallucinaties en introduceert de eerste benchmarkdataset genaamd CodeMirage. Verschillende modellen, waaronder GPT-4, worden geëvalueerd waarbij GPT-4 prominente resultaten behaalt. In contrast biedt Cossio (2025) een theoretisch kader waarin hallucinaties als onvermijdelijk worden beschouwd binnen alle architecturen en trainingsmethoden van LLMs. Hij maakt onderscheid tussen intrinsieke en extrinsieke hallucinaties, benadrukkend dat deze hallucinaties fundamentele limieten zijn en niet simpelweg bugs die kunnen worden opgelost. Beide studies dragen bij aan het begrip van hallucinaties maar vanuit verschillende perspectieven, waarbij de gemeenschappelijke uitdaging blijft om te zorgen voor betrouwbare detectie en extern toezicht.

## Methods for Hallucination Detection

In de zoektocht naar effectieve detectiemethoden voor hallucinaties presenteren Su et al. (2024) een innovatieve aanpak met het MIND-systeem, dat gebruikmaakt van interne toestanden van LLMs voor realtime detectie zonder handmatige labels. Het systeem presteert uitstekend op specifieke benchmarks, hoewel er mogelijkheden zijn voor verdere verbetering door het combineren van interne toestanden met tekstuele output. Aan de andere kant verkennen Liu et al. (2026) de detectie van hallucinaties door gebruik te maken van out-of-distribution (OOD) detectie met aangepaste geometrische detectoren, NCI en fDBD, die onzekerheden meten met AUROC-scores als resultaat. Hoewel beide voorstellen waardevolle vooruitgang bieden, blijft de uitdaging het verkrijgen van robuuste resultaten in dynamische modelomgevingen.

## Evaluation Metrics for Hallucination

Norman et al. (2025) benadrukken de noodzaak voor het ontwikkelen van reproduceerbare en door experts onderbouwde benchmarks voor hallucinatie-detectie van LLMs. Hun aanpak met domeinspecifieke experts leidt tot meer betrouwbare en geldige detectiemetingen, hoewel er kosten- en toegankelijkheidszorgen bestaan. Adewumi et al. (2024) introduceren de Simple Hallucination Index (SHI) als maatstaf voor valse attribuuttoeschrijving, wat wijst op de complexe relatie tussen modelprecisie en hallucinaties. Deze studies onderstrepen het belang van geharmoniseerde meetmethoden en de voortdurende evaluatie-uitdagingen binnen LLMs.

## Mitigating Hallucinations in Language Models

Yin et al. (2026) en Zhang et al. (2026) verkennen beide innovatieve benaderingen om hallucinaties in grote vision-taalmodellen (LVLMs) te mitigeren. Yin et al. introduceren Dynamic Multimodal Activation Steering (DMAS), een methode die vectoren dynamisch toepast tijdens inferentie, wat leidt tot significante prestatieverbeteringen. Zhang et al. richten zich op dynamische correctie via PSRD, waarbij beloningssignalen tijdens de inferentiefase worden geïntegreerd. Beide benaderingen bieden inzichten die het gebruik van uitgebreide datasets beperken en de behoefte aan dynamische correctie benadrukken.

## Impact of Data on Hallucination

De rol van data in het veroorzaken van hallucinaties in taalmodellen wordt vanuit verschillende invalshoeken bestudeerd. Kalai et al. (2023) presenteren een theoretisch kader dat de onvermijdelijkheid van hallucinaties stelt door een statistische ondergrens voor hallucinaties te onderkennen. Daarentegen richt Chen et al. (2023) zich op verbetering en correctie met PURR, een model dat corrupte tekstredactie automatiseert en een hogere attributiescore bereikt. Collectief illustreren deze studies het theoretisch onoplosbare karakter van hallucinaties, terwijl zij ook praktische correctievooruitgangen aanreiken.

De literatuur wijst op gemeenschappelijke uitdagingen binnen het bredere domein van hallucinatie-detectie in LLMs, waarbij de noodzaak voor efficiënte en dynamische detectie- en correctiemechanismen centraal staat. Hoewel diverse innovatieve methoden significante stappen vooruit representeren, blijven enkele grote lacunes en open vragen, zoals de effectiviteit van interdisciplinaire benaderingen en de integratie van domeinkennis, over om te worden onderzocht ten behoeve van betrouwbaardere LLM-toepassingen.

## Referenties

- Vibhor Agarwal, Yulong Pei, Salwa Alamir, Xiaomo Liu (2024). *CodeMirage: Hallucinations in Code Generated by Large Language Models*. http://arxiv.org/abs/2408.08333v2
- Manuel Cossio (2025). *A comprehensive taxonomy of hallucinations in Large Language Models*. http://arxiv.org/abs/2508.01781v1
- Weihang Su, Changyue Wang, Qingyao Ai, Yiran HU, Zhijing Wu, Yujia Zhou, Yiqun Liu (2024). *Unsupervised Real-Time Hallucination Detection based on the Internal States of Large Language Models*. http://arxiv.org/abs/2403.06448v2
- Litian Liu, Reza Pourreza, Yubing Jian, Yao Qin, Roland Memisevic (2026). *From Out-of-Distribution Detection to Hallucination Detection: A Geometric View*. http://arxiv.org/abs/2602.07253v4
- Justin D. Norman, Michael U. Rivera, D. Alex Hughes (2025). *The Case for Repeatable, Open, and Expert-Grounded Hallucination Benchmarks in Large Language Models*. http://arxiv.org/abs/2505.17345v2
- Tosin Adewumi, Nudrat Habib, Lama Alkhaled, Elisa Barney (2024). *On the Limitations of Large Language Models (LLMs): False Attribution*. http://arxiv.org/abs/2404.04631v2
- Jianghao Yin, Qin Chen, Kedi Chen, Jie Zhou, Xingjiao Wu, Liang He (2026). *Dynamic Multimodal Activation Steering for Hallucination Mitigation in Large Vision-Language Models*. http://arxiv.org/abs/2602.21704v1
- Yu Zhang, Chuyang Sun, Kehai Chen, Xuefeng Bai, Yang Xiang, Min Zhang (2026). *Mitigating Multimodal Hallucination via Phase-wise Self-reward*. http://arxiv.org/abs/2604.17982v1
- Adam Tauman Kalai, Santosh S. Vempala (2023). *Calibrated Language Models Must Hallucinate*. http://arxiv.org/abs/2311.14648v3
- Anthony Chen, Panupong Pasupat, Sameer Singh, Hongrae Lee, Kelvin Guu (2023). *PURR: Efficiently Editing Language Model Hallucinations by Denoising Language Model Corruptions*. http://arxiv.org/abs/2305.14908v1
