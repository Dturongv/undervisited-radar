import heapq
import json
import math
import pathlib
import statistics

for p in pathlib.Path('/input').glob('*.in'):
    rates = []
    ranks = []
    for g in json.load(open(p))['games']:
        if g['visits'] >= 25000:
            rates.append(
                sum(g['daily_visits'][-7:]) / (sum(g['daily_visits'][:7]) + 1)
            )
            continue
        age = g['days_since_release']
        d = [math.log(x + 1) for x in g['daily_visits'][-age:]]
        h = max(1, len(d) // 2)
        score = (
            statistics.mean(d[-3:])
            + 0.2 * (min(g['favorites'] / (g['visits'] + 1) * 100, 7) + 3)
            * (statistics.mean(d[-h:]) - statistics.mean(d[:h]))
            + 0.3 * math.log(age + 1)
        )
        if score > 8.6 and all(b - a < 1 for a, b in zip(d, d[1:])):
            ranks.append((score, g['id']))
    if statistics.median(rates) < 0.89:
        ranks = []
    json.dump(
        [g for _, g in heapq.nlargest(10, ranks)],
        open('/output/' + p.stem + '.out', 'w'),
    )
