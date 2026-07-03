def dfs(node, graph, visited):

    visited[node] = True

    for neighbor in graph[node]:

        if not visited[neighbor]:
            dfs(neighbor, graph, visited)


def mother_vertex(n, edges):

    graph = [[] for _ in range(n)]

    # graph build
    for u, v in edges:
        graph[u].append(v)

    visited = [False] * n

    last_finished = 0

    # Step 1
    for i in range(n):

        if not visited[i]:
            dfs(i, graph, visited)
            last_finished = i

    # Step 2
    visited = [False] * n

    dfs(last_finished, graph, visited)

    # check all visited
    for v in visited:

        if not v:
            return -1

    return last_finished


# INPUT
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []

print("Enter edges (u v):")

for _ in range(e):

    u, v = map(int, input().split())
    edges.append((u, v))

ans = mother_vertex(n, edges)

print("Mother Vertex:", ans)