from judge import Arena
from strategy import Strategy

k = 16
p = 0.1
max_queries = 100
start = (0, 3)
target = (15, 10)

N = 10
scores = []

for _ in range(N):
    strategy = Strategy(k, p, max_queries, start, target)
    arena = Arena(k, p, max_queries, start, target)
    score = k * k

    for q in range(max_queries):
        roads = strategy.formulate(q)
        result = arena.query(roads)
        if result:
            score = min(score, len(roads))
        strategy.update(roads, result, q)

    scores.append(score)

print("Total Trials:", N)
print("Average Score:", sum(scores) / N)
print("Scores:", scores)
