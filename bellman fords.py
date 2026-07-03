def bellman_ford(V, edges, src):

    # Step 1: Initialize distances
    dist = [float('inf')] * V
    dist[src] = 0

    # Step 2: Relax all edges (V-1) times
    for _ in range(V - 1):

        for u, v, w in edges:

            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # Step 3: Check for negative cycle
    for u, v, w in edges:

        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            print("Negative Weight Cycle Detected")
            return

    # Step 4: Print shortest distances
    print("\nShortest distances from source", src)

    for i in range(V):
        print(f"{src} -> {i} = {dist[i]}")


# ---------- INPUT ----------

V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

edges = []

print("Enter edges (u v w):")

for _ in range(E):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

src = int(input("Enter source vertex: "))

# ---------- FUNCTION CALL ----------

bellman_ford(V, edges, src)