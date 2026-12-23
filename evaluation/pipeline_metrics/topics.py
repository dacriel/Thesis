"""De acht evaluatieonderwerpen, uit acht CS-gebieden, met per onderwerp het gebied.

Criteria: methodefamilie + taak + voorwaarde; draait op de CPU-sandbox in enkele uren; geen downloads (synthetische
data, scikit-learn-datasets of de voorgeïnstalleerde MNIST/Fashion-MNIST/CIFAR-10); bekende standaardwerken. Geen ":"
(Windows weigert dat in bestandsnamen) en hoogstens 140 tekens (Windows-padlimiet); run_pipeline.check_topic
controleert dat."""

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
