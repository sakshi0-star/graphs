from collections import defaultdict

def count_paths(V, edges, src, dest):

    # Step 1: Build graph
    graph = defaultdict(list)

    for u, v in edges:

        graph[u].append(v)

        # For undirected graph use:
        # graph[v].append(u)

    # Step 2: DFS
    def dfs(node, visited):

        # Destination reached
        if node == dest:
            return 1

        visited.add(node)

        total_paths = 0

        for nei in graph[node]:

            if nei not in visited:

                total_paths += dfs(nei, visited)

        # Backtrack
        visited.remove(node)

        return total_paths

    return dfs(src, set())


# ---------- INPUT ----------

V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

edges = []

print("Enter directed edges (u v):")

for _ in range(E):

    u, v = map(int, input().split())
    edges.append((u, v))

src = int(input("Enter source vertex: "))
dest = int(input("Enter destination vertex: "))

# ---------- OUTPUT ----------

ans = count_paths(V, edges, src, dest)

print("\nTotal possible paths =", ans)