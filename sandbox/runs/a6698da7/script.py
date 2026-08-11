
print("Test vanuit de Python-wrapper!")
import networkx as nx
G = nx.Graph()
G.add_edge(1, 2)
print("Aantal knopen:", G.number_of_nodes())
