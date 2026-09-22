# ---------------------------------------------------------
# Onderwerpen-steekproef voor evaluatiepunt A (22 september 2026).
# ---------------------------------------------------------
# "A varied sample of CS subfields" vereist meer dan de 3 subdomeinen die
# toevallig al gedraaid waren (algoritmes/datastructuren x2, ML x1, allemaal
# vóór de multi-model-periode, dus nog steeds bruikbaar als schone, single-
# model gpt-4o-runs). Elk onderwerp hieronder is bewust zo gekozen dat het
# zich leent tot een UITVOERBAAR, MEETBAAR experiment (de pipeline voert
# immers zelf code uit) -- vakgebieden die eerder kwalitatief/observationeel
# van aard zijn (bv. zuivere HCI-gebruiksvriendelijkheidsstudies) zijn bewust
# NIET opgenomen, niet omdat ze onbelangrijk zijn, maar omdat de architectuur
# ze niet eerlijk zou kunnen testen.

# (onderwerp-string zoals aan run_pipeline.py gegeven, subveld-label voor de
# per-subveld-analyse in evaluate_pipeline_runs.py)
NEW_TOPIC_SAMPLE = [
    ("TCP congestion control algorithms", "networking"),
    ("query optimization techniques in relational databases", "databases"),
    ("consensus algorithms in distributed systems", "distributed_systems"),
    ("side-channel resistant implementations of cryptographic primitives", "security"),
    ("register allocation strategies in compiler design", "compilers_pl"),
    ("garbage collection algorithms in managed runtimes", "systems_pl"),
]

# Reeds bestaande, bruikbare runs (allemaal vóór 22 sep = vóór de multi-model-
# periode, dus nog altijd zuivere single-model gpt-4o-runs) -- meegeteld in de
# aggregatie, NIET opnieuw gedraaid.
EXISTING_TOPIC_SUBFIELDS = {
    "architecture design of neural networks": "machine_learning",
    "binary search tree balancing algorithms": "algorithms_data_structures",
    "hash table collision resolution strategies": "algorithms_data_structures",
}


def all_topic_subfields() -> dict:
    d = dict(EXISTING_TOPIC_SUBFIELDS)
    d.update({topic: subfield for topic, subfield in NEW_TOPIC_SAMPLE})
    return d
