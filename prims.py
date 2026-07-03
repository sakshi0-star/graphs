import heapq

def prim_mst(n, graph):
    visited = [False] * n
    min_heap = [(0, 0)]  # (weight, node)
    total_cost = 0

    while min_heap:
        w, u = heapq.heappop(min_heap)

        if visited[u]:
            continue

        visited[u] = True
        total_cost += w

        for v, wt in graph[u]:
            if not visited[v]:
                heapq.heappush(min_heap, (wt, v))

    return total_cost


# graph format: adjacency list
graph = {
    0: [(1, 2), (3, 6)],
    1: [(0, 2), (2, 3), (3, 8)],
    2: [(1, 3), (3, 7)],
    3: [(0, 6), (1, 8), (2, 7)]
}

print(prim_mst(4, graph))