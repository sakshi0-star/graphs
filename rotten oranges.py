from collections import deque

def rotten_oranges(grid, n, m):

    q = deque()

    fresh = 0

    # Step 1: Push all rotten oranges
    for i in range(n):
        for j in range(m):

            if grid[i][j] == 2:
                q.append((i, j, 0))

            elif grid[i][j] == 1:
                fresh += 1

    # Directions
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]

    time = 0

    # Step 2: BFS
    while q:

        x, y, t = q.popleft()

        time = max(time, t)

        for dx, dy in dirs:

            nx = x + dx
            ny = y + dy

            if (0 <= nx < n and
                0 <= ny < m and
                grid[nx][ny] == 1):

                # Rot the orange
                grid[nx][ny] = 2

                fresh -= 1

                q.append((nx, ny, t + 1))

    # Step 3: Check fresh oranges left
    if fresh > 0:
        return -1

    return time


# ---------- INPUT ----------

n = int(input("Enter number of rows: "))
m = int(input("Enter number of columns: "))

grid = []

print("Enter grid:")

for _ in range(n):

    row = list(map(int, input().split()))
    grid.append(row)

# ---------- FUNCTION CALL ----------

ans = rotten_oranges(grid, n, m)

# ---------- OUTPUT ----------

print("\nMinimum time =", ans)