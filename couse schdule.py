from collections import deque

def canFinish(numCourses, prerequisites):

    # Step 1: Build graph
    graph = [[] for _ in range(numCourses)]
    indegree = [0] * numCourses

    for course, prereq in prerequisites:

        graph[prereq].append(course)
        indegree[course] += 1

    # Step 2: Add indegree 0 nodes
    q = deque()

    for i in range(numCourses):
        if indegree[i] == 0:
            q.append(i)

    # Step 3: Topological Sort
    count = 0
    order = []

    while q:

        node = q.popleft()
        order.append(node)
        count += 1

        for neighbor in graph[node]:

            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                q.append(neighbor)

    # Step 4: Check cycle
    if count == numCourses:

        print("\nYes, all courses can be completed")
        print("One possible order:")
        print(*order)

    else:
        print("\nNo, cycle exists")
        print("All courses cannot be completed")


# ---------- INPUT ----------

numCourses = int(input("Enter number of courses: "))
m = int(input("Enter number of prerequisite pairs: "))

prerequisites = []

print("Enter prerequisite pairs (course prereq):")

for _ in range(m):

    course, prereq = map(int, input().split())
    prerequisites.append((course, prereq))

# ---------- FUNCTION CALL ----------

canFinish(numCourses, prerequisites)