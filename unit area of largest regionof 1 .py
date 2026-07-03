def dfs(grid, visited, i, j, n, m):

    # invalid cases
    if i < 0 or j < 0 or i >= n or j >= m:
        return 0

    if grid[i][j] == 0 or visited[i][j]:
        return 0

    visited[i][j] = True

    count = 1

    # 8 directions
    directions = [
        (-1,0), (1,0), (0,-1), (0,1),
        (-1,-1), (-1,1), (1,-1), (1,1)
    ]

    for dx, dy in directions:

        ni = i + dx
        nj = j + dy

        count += dfs(grid, visited, ni, nj, n, m)

    return count


def largest_region(grid, n, m):

    visited = [[False]*m for _ in range(n)]

    max_area = 0

    for i in range(n):

        for j in range(m):

            if grid[i][j] == 1 and not visited[i][j]:

                area = dfs(grid, visited, i, j, n, m)

                max_area = max(max_area, area)

    return max_area


# INPUT
n = int(input("Enter rows: "))
m = int(input("Enter columns: "))

grid = []

print("Enter grid:")

for _ in range(n):

    row = list(map(int, input().split()))
    grid.append(row)

print("Largest Region Area:", largest_region(grid, n, m))