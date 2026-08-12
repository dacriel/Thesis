import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import time
import json

# Verify the installation of required libraries
print("Verifying required libraries are installed...")

# Step 2: Implement a basic graph coloring algorithm (Greedy Algorithm)
def greedy_coloring(graph):
    coloring = {}
    for node in graph.nodes():
        available_colors = set(range(len(graph)))
        for neighbor in graph.neighbors(node):
            if neighbor in coloring:
                available_colors.discard(coloring[neighbor])
        coloring[node] = min(available_colors)
    return coloring

# Step 3: Integrate a specific optimization (smallest degree first ordering)
def optimized_greedy_coloring(graph):
    coloring = {}
    nodes = sorted(graph.nodes(), key=lambda x: graph.degree(x))
    for node in nodes:
        available_colors = set(range(len(graph)))
        for neighbor in graph.neighbors(node):
            if neighbor in coloring:
                available_colors.discard(coloring[neighbor])
        coloring[node] = min(available_colors)
    return coloring

# Step 4: Generate random graphs
def generate_random_graphs(num_graphs, num_nodes):
    graphs = []
    for _ in range(num_graphs):
        p = np.random.rand()
        graph = nx.erdos_renyi_graph(num_nodes, p)
        graphs.append(graph)
    return graphs

# Step 5 and 6: Apply both algorithms and measure performance
def evaluate_algorithms(graphs):
    results = {'greedy': {'times': [], 'colors_used': []},
               'optimized': {'times': [], 'colors_used': []}}

    for graph in graphs:
        # Measure Greedy Algorithm
        start_time = time.time()
        coloring = greedy_coloring(graph)
        exec_time = time.time() - start_time
        num_colors = len(set(coloring.values()))
        results['greedy']['times'].append(exec_time)
        results['greedy']['colors_used'].append(num_colors)

        # Measure Optimized Algorithm
        start_time = time.time()
        optimized_coloring = optimized_greedy_coloring(graph)
        exec_time = time.time() - start_time
        num_colors = len(set(optimized_coloring.values()))
        results['optimized']['times'].append(exec_time)
        results['optimized']['colors_used'].append(num_colors)

    return results

# Step 7: Visualize the results
def visualize_results(results):
    num_graphs = len(results['greedy']['times'])
    x = np.arange(num_graphs)

    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.bar(x - 0.2, results['greedy']['times'], 0.4, label='Greedy')
    plt.bar(x + 0.2, results['optimized']['times'], 0.4, label='Optimized')
    plt.xlabel('Graph Index')
    plt.ylabel('Time (seconds)')
    plt.title('Comparison of Execution Time')
    plt.legend()

    plt.subplot(1, 2, 2)
    plt.bar(x - 0.2, results['greedy']['colors_used'], 0.4, label='Greedy')
    plt.bar(x + 0.2, results['optimized']['colors_used'], 0.4, label='Optimized')
    plt.xlabel('Graph Index')
    plt.ylabel('Colors Used')
    plt.title('Comparison of Colors Used')
    plt.legend()

    plt.tight_layout()
    plt.savefig('/app/compare_results.png')
    plt.show()

# Step 8: Save the results to output.json
def save_results_to_file(results):
    output = {
        "greedy": {
            "average_time_seconds": np.mean(results['greedy']['times']),
            "average_colors_used": np.mean(results['greedy']['colors_used'])
        },
        "optimized": {
            "average_time_seconds": np.mean(results['optimized']['times']),
            "average_colors_used": np.mean(results['optimized']['colors_used'])
        }
    }
    with open("/app/output.json", "w") as f:
        json.dump(output, f, indent=4)
    print("Results successfully written to /app/output.json")

# Main execution flow
def main():
    print("Generating random graphs...")
    num_graphs = 10
    num_nodes = 50
    graphs = generate_random_graphs(num_graphs, num_nodes)

    print("Evaluating both algorithms...")
    results = evaluate_algorithms(graphs)

    print("Visualizing results...")
    visualize_results(results)

    print("Saving results to file...")
    save_results_to_file(results)

main()