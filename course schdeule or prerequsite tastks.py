from collections import deque

def prerequisite_tasks(V, prerequisites):

    # Step 1: Create graph
    graph = [[] for _ in range(V)]
    indegree = [0] * V

    # Build graph
    for u, v in prerequisites:
        graph[u].append(v)
        indegree[v] += 1

    # Step 2: Queue for indegree 0 nodes
    q = deque()

    for i in range(V):
        if indegree[i] == 0:
            q.append(i)

    # Step 3: Topological Sort
    count = 0

    while q:

        node = q.popleft()
        count += 1

        for nei in graph[node]:

            indegree[nei] -= 1

            if indegree[nei] == 0:
                q.append(nei)

    # Step 4: Check cycle
    if count == V:
        print("Yes, all tasks can be completed")
    else:
        print("No, cycle exists. Tasks cannot be completed")


# ---------- INPUT ----------

V = int(input("Enter number of tasks: "))
E = int(input("Enter number of prerequisite pairs: "))

prerequisites = []

print("Enter prerequisite pairs (u v):")
print("Meaning: u must be done before v")

for _ in range(E):
    u, v = map(int, input().split())
    prerequisites.append((u, v))

# ---------- FUNCTION CALL ----------

prerequisite_tasks(V, prerequisites)