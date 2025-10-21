"""
Assignment 1 – Basic TSP on Random Points
-----------------------------------------
- Generate random points in 2D space
- Represent as a graph using networkx
- Apply simple TSP heuristic (Nearest Neighbor or Greedy Insertion)
- Visualize tour using matplotlib

Usage:
    python tsp_basic.py --n 30 --heuristic nn
"""

import math
import random
import argparse
import matplotlib.pyplot as plt
import networkx as nx
import csv


def generate_points(n, width=100, height=100, seed=42):
    """Generate random (x, y) coordinates."""
    rng = random.Random(seed)
    return [(rng.uniform(0, width), rng.uniform(0, height)) for _ in range(n)]


def euclidean(p, q):
    """Compute Euclidean distance between two points."""
    return math.hypot(p[0] - q[0], p[1] - q[1])


def build_graph(points):
    """Build a complete weighted graph."""
    G = nx.Graph()
    for i, p in enumerate(points):
        G.add_node(i, pos=p)
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            G.add_edge(i, j, weight=euclidean(points[i], points[j]))
    return G


def nearest_neighbor(G, start=0):
    """Nearest Neighbor heuristic."""
    unvisited = set(G.nodes)
    tour = [start]
    unvisited.remove(start)
    current = start
    while unvisited:
        next_node = min(unvisited, key=lambda v: G[current][v]["weight"])
        tour.append(next_node)
        unvisited.remove(next_node)
        current = next_node
    return tour


def greedy_insertion(G, start=0):
    """Greedy Insertion heuristic."""
    nodes = list(G.nodes)
    if len(nodes) < 3:
        return nodes
    nearest = min((v for v in nodes if v != start), key=lambda v: G[start][v]["weight"])
    tour = [start, nearest]
    unvisited = set(nodes) - set(tour)

    while unvisited:
        best_node, best_pos, best_increase = None, None, float("inf")
        for w in unvisited:
            for i in range(len(tour)):
                u, v = tour[i], tour[(i + 1) % len(tour)]
                increase = G[u][w]["weight"] + G[w][v]["weight"] - G[u][v]["weight"]
                if increase < best_increase:
                    best_increase = increase
                    best_node, best_pos = w, i + 1
        tour.insert(best_pos, best_node)
        unvisited.remove(best_node)
    return tour


def plot_tour(G, tour, title="TSP Tour", filename="tsp_tour.png"):
    pos = nx.get_node_attributes(G, "pos")
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, node_size=200, node_color="lightblue", with_labels=True)
    edges = [(tour[i], tour[(i + 1) % len(tour)]) for i in range(len(tour))]
    nx.draw_networkx_edges(G, pos, edgelist=edges, width=2, edge_color="red")
    plt.title(title)
    plt.savefig(filename, dpi=150)
    plt.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=20)
    parser.add_argument("--heuristic", choices=["nn", "greedy"], default="nn")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    points = generate_points(args.n, seed=args.seed)
    G = build_graph(points)
    save_points(points)


    if args.heuristic == "nn":
        tour = nearest_neighbor(G)
        heuristic_name = "Nearest Neighbor"
    else:
        tour = greedy_insertion(G)
        heuristic_name = "Greedy Insertion"

    length = sum(G[tour[i]][tour[(i + 1) % len(tour)]]["weight"] for i in range(len(tour)))
    print(f"Heuristic: {heuristic_name}")
    print(f"Tour Length: {length:.2f}")
    print(f"Tour Order: {tour}")

    plot_tour(G, tour, title=f"{heuristic_name} | Length={length:.2f}")
    print("Saved: tsp_tour.png")



def save_points(points, filename="points.csv"):
    """Save generated random points to CSV file."""
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["index", "x", "y"])
        for i, (x, y) in enumerate(points):
            writer.writerow([i, x, y])
if __name__ == "__main__":
    main()
