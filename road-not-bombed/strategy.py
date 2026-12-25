from random import sample

class Strategy:
    def __init__(self, k, p, max_queries, start, target):
        self.k = k
        self.p = p
        self.max_queries = max_queries
        self.start = start
        self.target = target

        self.roads = set()
        for x in range(k):
            for y in range(k):
                self.roads.add((x, y))

        self.tried = set()

    def formulate(self, q):
        return self.roads

    def update(self, roads, result, q):
        if not result:
            self.roads = self.roads.union(self.tried)

        num = 1
        if q < 10:
            num = 10
        elif q < 30:
            num = 5
        elif q < 50:
            num = 3
        self.tried = set(sample(tuple(self.roads), k=num))
        self.roads = self.roads.difference(self.tried)
