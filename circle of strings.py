from collections import defaultdict

def isCircle(arr, n):

    # Graph
    graph = defaultdict(list)

    # indegree and outdegree
    indegree = defaultdict(int)
    outdegree = defaultdict(int)

    # Step 1: Build graph
    for s in arr:

        first = s[0]
        last = s[-1]

        graph[first].append(last)

        outdegree[first] += 1
        indegree[last] += 1

    # Step 2: Check indegree == outdegree
    all_chars = set(indegree.keys()) | set(outdegree.keys())

    for ch in all_chars:

        if indegree[ch] != outdegree[ch]:
            return False

    # Step 3: DFS for connectivity
    visited = set()

    start = arr[0][0]

    def dfs(node):

        visited.add(node)

        for nei in graph[node]:

            if nei not in visited:
                dfs(nei)

    dfs(start)

    # Step 4: Check all nodes visited
    for ch in all_chars:

        if ch not in visited:
            return False

    return True


# ---------- INPUT ----------

n = int(input("Enter number of strings: "))

arr = []

print("Enter strings:")

for _ in range(n):
    s = input()
    arr.append(s)

# ---------- OUTPUT ----------

if isCircle(arr, n):
    print("\nYes, Circle can be formed")
else:
    print("\nNo, Circle cannot be formed")