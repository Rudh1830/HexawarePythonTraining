# 1. Define the nodes (vertices) and connections (edges) of the graph
vertices = ["A", "B", "C", "D"]
edges = [("A", "B"), ("A", "C"),
         ("B", "D"), ("C", "D")]

# 2. Initialize an empty adjacency list (dictionary) where each vertex maps to an empty list
# Result: {'A': [], 'B': [], 'C': [], 'D': []}
graph = {v: [] for v in vertices}

# 3. Loop through each edge pair (u, v) and add the connection in both directions
# Both directions are added because this is an undirected graph
for u, v in edges:
    graph[u].append(v)  # Add v as a neighbor of u
    graph[v].append(u)  # Add u as a neighbor of v

# 4. Iterate through the dictionary and print each node along with its list of neighbors
for node, neighbors in graph.items():
    print(node, ":", neighbors)
