from collections import deque

def topological_sort(V, graph):

    # Step 1: Calculate indegree
    indegree = [0] * V

    for u in range(V):
        for v in graph[u]:
            indegree[v] += 1

    # Step 2: Push all nodes with indegree 0
    q = deque()

    for i in range(V):
        if indegree[i] == 0:
            q.append(i)

    topo_order = []

    # Step 3: BFS
    while q:

        u = q.popleft()
        topo_order.append(u)

        for v in graph[u]:

            indegree[v] -= 1

            if indegree[v] == 0:
                q.append(v)

    # Step 4: Check cycle
    if len(topo_order) != V:
        print("Cycle exists. Topological Sort not possible.")
    else:
        print("\nTopological Order:")
        print(*topo_order)


# ---------- INPUT ----------

V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

graph = [[] for _ in range(V)]

print("Enter directed edges (u v):")

for _ in range(E):
    u, v = map(int, input().split())
    graph[u].append(v)

# ---------- FUNCTION CALL ----------

topological_sort(V, graph)