from collections import deque

def nearest_one_distance(grid, n, m):

    # Result matrix
    dist = [[-1 for _ in range(m)] for _ in range(n)]

    q = deque()

    # Step 1: Push all cells having 1
    for i in range(n):
        for j in range(m):

            if grid[i][j] == 1:

                dist[i][j] = 0
                q.append((i, j))

    # Directions
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]

    # Step 2: BFS
    while q:

        x, y = q.popleft()

        for dx, dy in dirs:

            nx = x + dx
            ny = y + dy

            if 0 <= nx < n and 0 <= ny < m and dist[nx][ny] == -1:

                dist[nx][ny] = dist[x][y] + 1
                q.append((nx, ny))

    return dist


# ---------- INPUT ----------

n = int(input("Enter number of rows: "))
m = int(input("Enter number of columns: "))

grid = []

print("Enter matrix:")

for _ in range(n):

    row = list(map(int, input().split()))
    grid.append(row)

# ---------- FUNCTION CALL ----------

ans = nearest_one_distance(grid, n, m)

# ---------- OUTPUT ----------

print("\nDistance Matrix:")

for row in ans:
    print(*row)