import networkx as nx
import matplotlib.pyplot as plt

proteins = ["TNF-α", "IL-6", "MMP-3", "VEGF", "SAA"]

interactions = [
    ("TNF-α", "IL-6"),
    ("TNF-α", "MMP-3"),
    ("IL-6", "SAA"),
    ("TNF-α", "VEGF"),
    ("IL-6", "VEGF")
]

G = nx.Graph()

G.add_nodes_from(proteins)
G.add_edges_from(interactions)

print("--- Network Analysis Results ---")
print(f"Number of nodes (proteins): {G.number_of_nodes()}")
print(f"Number of edges (interactions): {G.number_of_edges()}")


degree_centrality = nx.degree_centrality(G)
print("\nDegree Centrality:")
for protein, centrality in sorted(degree_centrality.items()):
    print(f"{protein}: {centrality:.2f}")

most_central_protein = max(degree_centrality, key=degree_centrality.get)
print(f"\nA most central protein (hub) in this network is: {most_central_protein}")
print("---------------------------------")


plt.figure(figsize=(8, 6))

pos = nx.spring_layout(G, seed=42)

nx.draw(G, pos,
        with_labels=True,
        node_color='skyblue',
        node_size=3000,
        edge_color='gray',
        font_size=12,
        font_weight='bold')
plt.title("Simplified Protein-Protein Interaction Network in Rheumatoid Arthritis")

plt.show()