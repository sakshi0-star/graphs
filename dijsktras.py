import heapq

def dijkstra(V, graph, src):
    dist = [float('inf')] * V
    dist[src] = 0

    pq = []
    heapq.heappush(pq, (0, src))   # (distance, node)

    while pq:
        d, u = heapq.heappop(pq)

        # Skip if already found shorter path
        if d > dist[u]:
            continue

        for v, wt in graph[u]:

            if dist[u] + wt < dist[v]:
                dist[v] = dist[u] + wt
                heapq.heappush(pq, (dist[v], v))

    return dist


# ---------- INPUT ----------

V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

graph = [[] for _ in range(V)]

print("Enter edges (u v w):")

for _ in range(E):
    u, v, w = map(int, input().split())

    # Undirected graph
    graph[u].append((v, w))
    graph[v].append((u, w))

src = int(input("Enter source vertex: "))

# ---------- OUTPUT ----------

distances = dijkstra(V, graph, src)

print("\nShortest distances from source:", src)

for i in range(V):
    print(f"{src} -> {i} = {distances[i]}")