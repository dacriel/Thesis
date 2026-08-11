print("Dit draait binnen de sandbox!")
import networkx as nx
G = nx.Graph()
G.add_edge(1, 2)
print("Graaf heeft", G.number_of_nodes(), "knopen")