# Inzichten in Balanceringsalgoritmen voor Binaire Zoekbomen

Binaire zoekbomen vormen de ruggengraat van veel gegevensstructuren in informatica, en het efficiënt balanceren ervan is cruciaal voor hun prestaties. Dit hoofdstuk behandelt een scala aan technieken om binaire zoekbomen in balans te brengen, beginnend met een introductie tot boom-balancering. Vervolgens worden AVL-boomialgoritmen besproken, gevolgd door innovaties in Red-Black Tree algoritmen. Daarna worden splay tree implementaties en optimalisaties behandeld, met een blik op B-Trees in database systemen. Elke sectie biedt unieke inzichten en benaderingen om boomstructuren efficiënter te maken.

## Introduction to Tree Balancing

In de studie van binaire zoekboom (BST) balancering ziet Ruzankin (2019) het construeren van BST's met minimale hoogte als een kernprobleem, met als doel een nieuwe, efficiënte niet-recursieve methode te ontwikkelen met een O(N) tijdcomplexiteit en O(1) geheugengebruik. Het voorgestelde algoritme gebruikt de binaire representatie van array-indexen om niveaus te berekenen, maar kan echter leiden tot een Boom die niet volledig gebalanceerd is in de zin van AVL-bomen. Het biedt wel een mogelijke O(log N) tijdsverbetering voor aanpassing naar complete BST's en kan efficiënt parallel worden uitgevoerd.

Brodal (2024) richt zich op een bottom-up benadering waarin balancing zonder expliciete balanceringinformatie wordt bereikt. Door een op kans gebaseerd systeem toe te passen, zoals een muntenworp, worden balsafwegingen laagcomplex uitgevoerd met verwachte O(1) tijd voor elke insertie. Echter blijkt dat hoewel sommige volgordes voldoen aan logaritmische diepteverwachtingen, anderen leiden tot lineaire diepte, waardoor deze methodes in zulke gevallen niet concurrerend zijn.

Ragde (2014) onderzoekt de simplificatie van AA-bomen binnen functionele programmeeromgevingen. Volgens de extractie biedt deze aanpak een functionele en pedagogisch nuttige manier van implementatie, zonder substantiële kwantitatieve verbeteringen in efficiëntie te vermelden. De eenvoud in gebruik en uitleg wordt echter beschouwd als een pedagogisch voordeel, vooral nuttig in educatieve contexten.

Zeutouo et al. (2022) leveren een parallelle methodologie voor beroep op het OBST-probleem door toepassing van de vier-splitting techniek op een CGM-model. Hoewel de exacte snelheidsverbetering van 5.27 tot 7.78, zoals gerapporteerd, deels lijkt te zijn gebaseerd op tabelinformatie, zorgt de vier-splitting techniek voor aanzienlijke vermindering van globale communicatietijd en verbetering van efficiency in grote datasets. De strategie blijkt gevoelig voor het aantal fragmentaties, wat afhangt van de netwerkarchitectuur en invoergrootte, hoewel specificaties van een “ideaal” aantal fragmentaties niet expliciet zijn genoemd.

Over het geheel tonen deze studies de variëteit aan benaderingen voor boom-balancering, elk met specifieke voordelen en beperkingen. Hoewel er vooruitgang is geboekt in de efficiëntie en eenvoud, blijven enkele methodes niet altijd optimal in alle omstandigheden, met het potentieel voor verdere verfijning en testen afhankelijk van specifieke use-cases en technologieën.

## AVL Tree Algorithms

In de studie van AVL-boomalgoritmen laat elk besproken paper een verschillende benadering zien om de efficiëntie en toepasbaarheid van AVL-bomen te verbeteren.

Het paper van Amani et al. (2015) onderzoekt de geamortiseerde rotatiekosten bij AVL-bomen tijdens frequent afwisselende invoegingen en verwijderingen. Ze tonen aan dat een certain sequentie van deze bewerkingen in specifieke AVL-bomen, bekend als ‘dure’ AVL-bomen, Θ(n log n) rotaties kan veroorzaken. Dit suggereert dat, zelfs wanneer AVL-bomen efficiënt functioneren in termen van hoogte, de rotatiekosten aanzienlijk kunnen blijken in specifieke sequenties van bewerkingen.

Jugé (2024) daarentegen onderzoekt top-down updatealgoritmen voor AVL-bomen, een aanpak die normaal bottom-up werd uitgevoerd. De auteurs rapporteren dat hun voorgestelde top-down algoritme een constante hoeveelheid schrijfoperaties in geamortiseerde termen vereist, een aanzienlijke verbetering in vergelijking met traditionele methoden die Θ(log(n)) schrijven vereisen. Dit kan AVL-bomen efficiënter en competitiever maken ten opzichte van andere gestructureerde binaire zoekbomen.

Desai et al. (2025) richten zich op het optimaliseren van AVL-bomen voor gebruik in PCM door het introduceren van het HART schema. Dit hybride adresseringssysteem vermindert bitflips aanzienlijk, wat direct bijdraagt aan een verbeterde duurzaamheid en energie-efficiëntie van PCM, met resultaten die een bitflip-reductie van 84.7% laten zien in vergelijking met willekeurige adressering.

Elk paper benadert AVL-boomproblematiek vanuit verschillende hoeken, met focus op rotatiekosten, update-efficiënties, en optimale gebruik van hardware-specifieke geheugenstructuren. Hoewel deze papers gezamenlijk een breed overzicht bieden van de huidige ontwikkelingen in AVL-boom algoritmen, kunnen complexiteit en specifieke testomgevingen potentiële beperkingen vormen voor bredere toepassingen.

## Red-Black Tree Algorithms

In de context van Red-Black Tree algoritmen, levert het werk van Sainz-Palacios (2019) een innovatieve bijdrage door flat combining toe te passen. Het paper analyseert de haalbaarheid van het samenvoegen van bewerkingen binnen een red-black tree, ondanks de complexiteit van het beïnvloeden van verschillende delen van de boom. Verschillende versies van de techniek werden geëvalueerd, waarbij versie 6 de beste prestaties toonde, voornamelijk vanwege het gebruik van thread-local variabelen voor synchronisatie. Een significante uitdaging blijft de efficiëntie wanneer het aantal threads toeneemt, gezien versie 6 slecht presteerde na 45 threads. Deze tekortkomingen benadrukken de beperkingen van synchronisatie en paralleliteit binnen deze aanpak, vooral bij verhoogde belasting en geheugengebruik.

Het onderzoek van Ghiasi-Shirazi et al. (2020) introduceert het Parity-Seeking Delete Algorithm om de complexiteit van klassieke delete-algoritmen binnen rode-zwarte bomen te reduceren. Hoewel de auteurs rapporteren dat hun methode vergelijkbare prestaties levert met klassieke algoritmen qua uitvoeringstijd en rotaties, tonen ze duidelijk verbeterde efficiëntie ten opzichte van LLRB-bomen. Het algoritme is bedoeld voor 2-3-4 RB-bomen en lijkt efficiënter te presteren, wat vooral nuttig is in pedagogische settings waarin eenvoud en intuïtie cruciaal zijn.

In een ander interessante benadering, belicht door Khadiev et al. (2022), wordt de 'Walking Tree'-techniek gepresenteerd om zelf-balancerende structuren, zoals Red-Black bomen, te optimaliseren voor quantumcomputing. Zij richten zich op het behoud van asymptotische complexiteitsvoordelen, zelfs in situaties waarin probabilistische fouten optreden. De auteurs rapporteren theoretische resultaten waarin de complexiteit O(log(N/ε)) voor basisoperaties behouden blijft, ondanks de aanwezigheid van ruis, hoewel de praktijktests in de rapportage niet expliciet worden vermeld.

Tenslotte, Blelloch et al. (2016) onderzoeken de efficiëntie van parallelle algoritmen voor ordeningstoepassingen binnen gebalanceerde boomstructuren, inclusief Red-Black bomen. Hoewel Adams' algoritmen die zij evalueerden werk-efficiënt zijn, benadrukt hun onderzoek dat de implementaties bij 64 cores een snelheidsverhoging van meer dan 45 keer kunnen behalen. Echter, deze bevindingen moeten binnen de context van specifieke implementaties worden begrepen.

Over het algemeen tonen deze studies de veelzijdigheid en voortdurende aanpassingen van Red-Black tree algoritmen, terwijl ze ook de huidige beperkingen in termen van parallelle efficiëntie en implementatie-uitdagingen benadrukken.

## Splay Tree Implementations

In de context van Splay Tree implementaties onderzoeken verschillende auteurs hoe dergelijke structuren kunnen worden geoptimaliseerd en geanalyseerd. Het werk van Dorfman et al. (2018) onderzoekt de verbeterde tijdsgrenzen voor multipass pairing heaps en path-balanced binary search trees. Door gebruik te maken van een potentiaalfunctie, verbeteren ze de operationele tijd van path-balanced BST's tot O(log n · 2log∗n · (log∗n)²). Deze uitkomsten naderen de theoretische minima en zijn de eerste significante verbeteringen in decennia.

Chalermsook et al. (2015) onderzoeken patronen in toegangsequenties bij BST's in het licht van de conjectuur van dynamische optimaliteit. Zij beschrijven de complexiteit via een patroon-vermijdingsparameter en vonden belangrijke resultaten met betrekking tot de Greedy BST in pre-order sequenties. Hier bereikt Greedy bijna lineaire kosten met lineaire preprocessing, wat nieuwe bovenlimieten oplevert die niet vastgehouden worden door andere BST-algoritmes.

Dezelfde auteurs, in een ander paper, onderzoeken waarom sommige self-adjusting BST's, zoals splay trees, voldoen aan het accesslemma. Door dieptehalvering en potentiaalverschillen te analyseren, tonen ze aan dat de path-balance heuristiek sterke operationele kenmerken heeft. Hoewel de extractie suggereert dat er onnauwkeurigheden zijn, levert de studie waardevolle inzichten in de dieptehalveringstechnieken en hun efficiëntie in BST's (Chalermsook et al., 2015).

Tot slot introduceren Aksenov et al. (2026) een geharmoniseerde rotatietechniek voor concurrerende splay-gebaseerde bomen die beter presteren onder scheve werkbelastingen zoals 95/5 en 99/1 verdelingen. Hoewel de extractie sommige prestatieclaims relativiseert, rapporteren de auteurs enige doorvoerverbetering bij experimenten, met name bij het omgaan met scheve belastingen.

De onderzoeken naar Splay Tree implementaties variëren van theoretische analyse tot praktische optimalisatie, wat een genuanceerd begrip biedt van zowel hun beperkingen als mogelijkheden. Echter, meer empirisch bewijs en verduidelijking van beperkingen zijn nodig om de toepasbaarheid en efficiëntie volledig te evalueren.

## B-Trees in Database Systems

Het gebruik van B-Trees in databasesystemen wordt herbekeken in het paper van Dittrich et al. (2020), waarin de auteurs de traditionele aanpak van indexstructuren in vraag stellen. Het paper pleit voor een paradigmaverschuiving waarin indexen niet langer worden gezien als vaststaande entiteiten, maar als configureerbare samenstellingen van parameters. Dit kan significant de manier verbeteren waarop indexen worden gegenereerd en afgestemd op specifieke workloads en optimalisatiedoelstellingen. De auteurs introduceren het GENE-framework, dat genetische algoritmen toepast om indexstructuren automatisch te genereren. Het algoritme begint met een initiële populatie van indexen en optimaliseert deze door mutaties door te voeren. Deze aanpak maakt gebruik van structurele bouwstenen, invarianten, en beslissingen over de interne lay-out van knooppunten.

De resultaten van hun studie benadrukken dat het GENE-framework niet alleen in staat is om bekende indexen opnieuw te ontdekken, maar ook om nieuwe hybride indexen te creëren die een superieure prestatie leveren in vergelijking met hun handmatig ontworpen tegenhangers. Hoewel exacte kwantitatieve prestatiecijfers niet worden gerapporteerd, suggereren de bevindingen dat gegenereerde indexen een veelbelovende stap zijn in het ontwerp van indexstructuren. 

Het ontbreekt echter aan details over beperkingen of potentiële nadelen van hun benadering, die waardevol zouden kunnen zijn voor verder onderzoek. De voorgestelde aanpak kan belangwekkende gevolgen hebben voor de efficiëntie van databasebeheer, maar voor een volledig begrip van de robuustheid en toepasbaarheid zijn meer uitgebreide evaluaties noodzakelijk.

## Comparison of Balancing Techniques

Voor dit subonderwerp werden geen bruikbare papers gevonden.

Over het gehele hoofdstuk heen komen diverse strategieën voor het balanceren van binaire zoekbomen naar voren, elk met hun eigen voordelen en tekortkomingen. Een opvallende overeenkomst is de toepassing van concurrente structuren in zowel AVL- als Splay-bomen. Het werk van Aksenov et al. (2026) komt bijvoorbeeld zowel in de AVL-boomalgoritmen als in de Splay Tree-implementaties naar voren. In deze studies worden concurrerende splay-gebaseerde bomen en AVL-structuren onderzocht, waarbij vergelijkbare uitdagingen in prestaties onder scheve werkbelastingen zichtbaar zijn. Dit wijst op een doorlopende behoefte aan optimalisatie van concurrerende, zelf-balancerende structuren binnen verschillende contexten.

Ondanks de vooruitgang blijven er open vragen en uitdagingen, zoals de noodzaak voor meer empirisch bewijs en praktische evaluaties van sommige theoretische bevindingen. Daarnaast blijft de complexiteit van synchronisatie en parallelle uitvoering, zoals bij Red-Black boomalgoritmen, een aandachtspunt. Er liggen ook kansen in de verdere ontwikkeling van genetisch-algoritme-gerichte aanpakken voor B-Trees in databasesystemen, hoewel meer onderzoek nodig is naar hun haalbaarheid en robuustheid. Het onderzoek naar binary search tree balancing is nog verre van voltooid, en toekomstige studies zullen noodzakelijk zijn om de nuances en beperkingen van verschillende technieken te overwinnen.

## Referenties

- Pavel S. Ruzankin (2019). *A fast algorithm for constructing balanced binary search trees*. http://arxiv.org/abs/1902.02499v4 — arXiv-preprint (geen peer-reviewed publicatie gevonden via OpenAlex).
- Gerth Stølting Brodal (2024). *Bottom-up Rebalancing Binary Search Trees by Flipping a Coin*. http://arxiv.org/abs/2404.08287v1 — arXiv-preprint (gevonden op OpenAlex, maar geen peer-reviewed venue).
- Prabhakar Ragde (2014). *Simple Balanced Binary Search Trees*. http://arxiv.org/abs/1412.4882v1 — arXiv-preprint (geen peer-reviewed publicatie gevonden via OpenAlex).
- Jerry Lacmou Zeutouo, Vianney Kengne Tchendji, Jean Frederic Myoupo (2022). *Four-splitting based coarse-grained multicomputer parallel algorithm for the optimal binary search tree problem*. http://arxiv.org/abs/2207.06083v2 — arXiv-preprint (gevonden op OpenAlex, maar geen peer-reviewed venue).
- Mahdi Amani, Kevin A. Lai, Robert E. Tarjan (2015). *Amortized Rotation Cost in AVL Trees*. http://arxiv.org/abs/1506.03528v1 — arXiv-preprint (geen peer-reviewed publicatie gevonden via OpenAlex).
- Vincent Jugé (2024). *Efficient top-down updates in AVL trees*. http://arxiv.org/abs/2411.09531v1 — arXiv-preprint (geen peer-reviewed publicatie gevonden via OpenAlex).
- Mahek Desai, Apoorva Rumale, Marjan Asadinia (2025). *HART: A Hybrid Addressing Scheme for Self-Balancing Binary Search Trees in Phase Change Memory (PCM)*. http://arxiv.org/abs/2511.03994v1 — peer reviewed gepubliceerd bij een tijdschrift/conferentie.
- Vitaly Aksenov, Rene van Bevern, Artem Shilkin (2026). *Concurrent Splay-Based Tree*. http://arxiv.org/abs/2606.28889v1 — arXiv-preprint (geen peer-reviewed publicatie gevonden via OpenAlex).
- Sergio Sainz-Palacios (2019). *Flat combined Red Black Trees*. http://arxiv.org/abs/1912.11417v1 — arXiv-preprint (geen peer-reviewed publicatie gevonden via OpenAlex).
- Kamaledin Ghiasi-Shirazi, Taraneh Ghandi, Ali Taghizadeh, Ali Rahimi-Baigi (2020). *Revisiting 2-3 Red-Black Trees with a Pedagogically Sound yet Efficient Deletion Algorithm: The Parity-Seeking Delete Algorithm*. http://arxiv.org/abs/2004.04344v3 — arXiv-preprint (gevonden op OpenAlex, maar geen peer-reviewed venue).
- Kamil Khadiev, Nikita Savelyev, Mansur Ziatdinov, Denis Melnikov (2022). *Noisy Tree Data Structures and Quantum Applications*. http://arxiv.org/abs/2210.11197v2 — peer reviewed gepubliceerd bij Mathematics.
- Guy Blelloch, Daniel Ferizovic, Yihan Sun (2016). *Parallel Ordered Sets Using Join*. http://arxiv.org/abs/1602.02120v4 — arXiv-preprint (gevonden op OpenAlex, maar geen peer-reviewed venue).
- Dani Dorfman, Haim Kaplan, László Kozma, Seth Pettie, Uri Zwick (2018). *Improved bounds for multipass pairing heaps and path-balanced binary search trees*. http://arxiv.org/abs/1806.08692v1 — peer reviewed gepubliceerd bij DROPS (Schloss Dagstuhl – Leibniz Center for Informatics).
- Parinya Chalermsook, Mayank Goswami, Laszlo Kozma, Kurt Mehlhorn, Thatchaphol Saranurak (2015). *Pattern-avoiding access in binary search trees*. http://arxiv.org/abs/1507.06953v1 — peer reviewed gepubliceerd bij een tijdschrift/conferentie.
- Parinya Chalermsook, Mayank Goswami, Laszlo Kozma, Kurt Mehlhorn, Thatchaphol Saranurak (2015). *Self-Adjusting Binary Search Trees: What Makes Them Tick?*. http://arxiv.org/abs/1503.03105v2 — arXiv-preprint (geen peer-reviewed publicatie gevonden via OpenAlex).
- Jens Dittrich, Joris Nix, Christian Schön (2020). *There is No Such Thing as an "Index"! or: The next 500 Indexing Papers*. http://arxiv.org/abs/2009.10669v2 — arXiv-preprint (geen peer-reviewed publicatie gevonden via OpenAlex).
