from collections import deque

def topological_sort(n, edges):

    graph = [[] for _ in range(n)]
    indegree = [0] * n

    # graph build
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    queue = deque()

    # indegree 0 nodes
    for i in range(n):
        if indegree[i] == 0:
            queue.append(i)

    topo = []

    while queue:

        node = queue.popleft()
        topo.append(node)

        for neighbor in graph[node]:

            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    # cycle check
    if len(topo) != n:
        print("Cycle exists")

    else:
        print("Topological Order:")
        print(*topo)


# INPUT
n = int(input("Enter number of nodes: "))
e = int(input("Enter number of edges: "))

edges = []

print("Enter edges (u v):")

for _ in range(e):
    u, v = map(int, input().split())
    edges.append((u, v))

topological_sort(n, edges)