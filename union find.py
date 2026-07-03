class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x, y):
        px = self.find(x)
        py = self.find(y)

        if px == py:
            return False  # cycle detected

        # union by rank
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
        elif self.rank[px] > self.rank[py]:
            self.parent[py] = px
        else:
            self.parent[py] = px
            self.rank[px] += 1

        return True


def has_cycle(n, edges):
    dsu = DSU(n)

    for u, v in edges:
        if not dsu.union(u, v):
            return True

    return False


# Example usage
n = 4
edges = [
    (0, 1),
    (1, 2),
    (2, 3),
    (3, 0)   # cycle here
]

print(has_cycle(n, edges))  # Output: True