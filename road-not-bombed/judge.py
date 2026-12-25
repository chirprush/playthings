from random import random

class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = dict()
        for i in range(n):
            self.adj[i] = []

    def add(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)

    def has_path(self, s, t, pred):
        visited = [False] * self.n
        def dfs(v):
            if visited[v]:
                return False
            visited[v] = True
            for u in self.adj[v]:
                if not pred(u):
                    continue
                if u == t:
                    return True
                if dfs(u):
                    return True
            return False

        return dfs(s)

class Grid(Graph):
    def __init__(self, k):
        super().__init__(k * k)
        self.k = k

        for x in range(k):
            for y in range(k):
                if x < k - 1:
                    self.add(self.idx((x, y)), self.idx((x + 1, y)))
                if y < k - 1:
                    self.add(self.idx((x, y)), self.idx((x, y + 1)))

    def idx(self, v):
        x, y = v
        # assert(0 <= x < k and 0 <= y < k)
        return self.k * y + x

class Arena:
    def __init__(self, k, p, max_queries, start, target):
        self.k = k
        self.p = p
        self.grid = Grid(k)

        self.max_queries = max_queries
        self.used_queries = 0

        self.start = start
        self.target = target

        self.bombs = set()
        for x in range(k):
            for y in range(k):
                if random() < p:
                    self.bombs.add((x, y))

    def query(self, roads):
        if self.used_queries >= self.max_queries:
            return False
        self.used_queries += 1
        for (x, y) in roads:
            if not (0 <= x < self.k and 0 <= y < self.k):
                return False
        allowed = {self.grid.idx(v) for v in roads - self.bombs}
        pred = lambda v : v in allowed
        return self.grid.has_path(self.grid.idx(self.start), self.grid.idx(self.target), pred)
