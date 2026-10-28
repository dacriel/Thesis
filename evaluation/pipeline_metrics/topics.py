# ---------------------------------------------------------
# Onderwerpen-steekproef voor evaluatiepunt A (22 september 2026, herzien).
# ---------------------------------------------------------
# EERSTE versie van deze steekproef spreidde bewust over verschillende
# CS-subvelden (netwerken, databases, ...). Herzien op basis van concrete
# richtlijnen van de promotoren: "Specify topic further 'neural architecture
# design for ...'" en "Topics into direction of architecture design of
# efficient models for edge devices". De steekproef test dus NIET langer
# breed over CS, maar VARIEERT WEL nog steeds -- nu binnen die richting, over
# verschillende (toepassingsdomein x doelapparaat)-combinaties, zodat er nog
# altijd iets zinvols te zeggen valt over generalisatie/succesratio.
#
# Elk onderwerp is bewust nog steeds UITVOERBAAR/MEETBAAR (de pipeline voert
# immers zelf code uit).

# (onderwerp-string zoals aan run_pipeline.py gegeven, label voor de
# per-groep-analyse in evaluate_pipeline_runs.py -- hier: toepassing x device)
NEW_TOPIC_SAMPLE = [
    ("neural architecture design for image classification on resource-constrained microcontrollers", "vision_mcu"),
    ("neural architecture design for low-latency object detection on edge GPUs", "vision_edge_gpu"),
    ("neural architecture design for keyword spotting on battery-powered microcontrollers", "audio_mcu"),
    ("neural architecture design for time-series anomaly detection on IoT sensor nodes", "sensor_iot"),
    ("neural architecture design for real-time semantic segmentation on mobile devices", "vision_mobile"),
    ("neural architecture design for text classification on edge inference accelerators", "nlp_edge"),
]

# Reeds bestaande, bruikbare runs (allemaal vóór 22 sep = vóór de multi-model-
# periode, dus nog altijd zuivere single-model gpt-4o-runs) -- meegeteld in de
# aggregatie, NIET opnieuw gedraaid.
#
# De 4 runs op het GENERIEKE "architecture design of neural networks" (vóór
# deze herziening, niet edge-gespecifieerd) zijn precies het soort onderwerp
# waar de promotoren op wijzen. In plaats van ze te schrappen: bewust
# hergebruikt als CONTRASTGROEP ("generiek/ondergespecifieerd" vs. de 6
# nieuwe, wél gespecifieerde onderwerpen) -- laat toe om zelfs te tonen OF
# specificiteit van het onderwerp de pipeline-prestatie beïnvloedt.
#
# De 2 algoritme-runs (binary search tree, hash table) liggen volledig buiten
# deze richting (geen neural architecture) -- expliciet gelabeld als
# 'out_of_scope_voor_puntje_A' zodat ze niet stilzwijgend meetellen in de
# per-groep-analyse hieronder, maar wel bruikbaar blijven voor andere
# evaluatiepunten later (bv. F, reproduceerbaarheid).
EXISTING_TOPIC_SUBFIELDS = {
    "architecture design of neural networks": "neural_arch_generic_unspecified",
    "binary search tree balancing algorithms": "out_of_scope_voor_puntje_A",
    "hash table collision resolution strategies": "out_of_scope_voor_puntje_A",
}


# ---------------------------------------------------------
# Evaluatieset van het evaluatieplan (28 okt 2026, architecture-v1).
# ---------------------------------------------------------
# Acht onderwerpen uit acht CS-gebieden, zodat succes niet te verklaren is door het ene gebied waarop de
# pipeline ontwikkeld werd (data-augmentatie, enkel nog voor de validatierun). Criteria: methodefamilie + taak
# + voorwaarde; draait op de CPU-sandbox in enkele uren; geen downloads (synthetische data, scikit-learn-
# datasets of de voorgeïnstalleerde MNIST/Fashion-MNIST/CIFAR-10); bekende standaardwerken. Het laatste
# onderwerp is letterlijk dat van de septemberrun (NEW_TOPIC_SAMPLE[0]): vergelijking oude vs. nieuwe
# architectuur op hetzelfde onderwerp. Volledige motivering: het evaluatieplan. Geen ":" (Windows weigert dat in
# bestandsnamen) en hoogstens 140 tekens (Windows-padlimiet); run_pipeline.check_topic controleert dat.
EVALUATION_TOPICS = [
    ("Accuracy-memory trade-offs of Bloom filter variants and HyperLogLog for membership and cardinality "
     "estimation on streaming data", "algorithms_data_structures"),
    ("Simulated annealing, genetic algorithms and ant colony optimisation for the travelling salesman problem "
     "under equal compute budgets", "combinatorial_optimisation"),
    ("Learned index structures versus B-trees for in-memory range lookups on synthetic key distributions",
     "data_management"),
    ("TCP congestion control (Reno, CUBIC, BBR) under varying bandwidth-delay products and random loss in a "
     "discrete-event simulation", "computer_networks"),
    ("Loss-based membership inference attacks against small-data image classifiers and the effect of weight "
     "decay and label smoothing", "security_privacy"),
    ("Coverage-guided versus random input generation for detecting seeded faults (mutants) in Python functions",
     "software_engineering"),
    ("Gradient-boosted trees versus neural networks on small tabular datasets", "machine_learning"),
    ("neural architecture design for image classification on resource-constrained microcontrollers",
     "embedded_ml"),
]


def all_topic_subfields() -> dict:
    d = dict(EXISTING_TOPIC_SUBFIELDS)
    d.update({topic: subfield for topic, subfield in NEW_TOPIC_SAMPLE})
    d.update({topic: area for topic, area in EVALUATION_TOPICS})
    return d
