from collections import deque

def min_steps_knight(N, knight, target):

    # All 8 knight moves
    moves = [
        (2,1), (2,-1),
        (-2,1), (-2,-1),
        (1,2), (1,-2),
        (-1,2), (-1,-2)
    ]

    # Queue => (x, y, distance)
    q = deque()

    q.append((knight[0], knight[1], 0))

    visited = set()

    visited.add((knight[0], knight[1]))

    # BFS
    while q:

        x, y, dist = q.popleft()

        # Target reached
        if (x, y) == (target[0], target[1]):
            return dist

        for dx, dy in moves:

            nx = x + dx
            ny = y + dy

            # Check valid cell
            if (1 <= nx <= N and
                1 <= ny <= N and
                (nx, ny) not in visited):

                visited.add((nx, ny))

                q.append((nx, ny, dist + 1))

    return -1


# ---------- INPUT ----------

N = int(input("Enter size of chessboard: "))

print("Enter knight position (x y):")
kx, ky = map(int, input().split())

print("Enter target position (x y):")
tx, ty = map(int, input().split())

# ---------- FUNCTION CALL ----------

ans = min_steps_knight(N, (kx, ky), (tx, ty))

# ---------- OUTPUT ----------

print("\nMinimum steps =", ans)