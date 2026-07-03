from collections import defaultdict

def path_exists(V, edges, src, dest):

    # Step 1: Build graph
    graph = defaultdict(list)

    for u, v in edges:

        graph[u].append(v)
        graph[v].append(u)   # remove for directed graph

    # Step 2: DFS
    visited = set()

    def dfs(node):

        # Destination found
        if node == dest:
            return True

        visited.add(node)

        for nei in graph[node]:

            if nei not in visited:

                if dfs(nei):
                    return True

        return False

    return dfs(src)


# ---------- INPUT ----------

V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

edges = []

print("Enter edges (u v):")

for _ in range(E):

    u, v = map(int, input().split())
    edges.append((u, v))

src = int(input("Enter source node: "))
dest = int(input("Enter destination node: "))

# ---------- OUTPUT ----------

if path_exists(V, edges, src, dest):

    print("\nYes, path exists")

else:

    print("\nNo path exists")