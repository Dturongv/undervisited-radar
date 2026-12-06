import json
from math import log
from pathlib import Path
from statistics import mean, median

for p in Path('/input').glob('*.in'):
    games = json.load(open(p))['games']
    drift = median(
        sum(g['daily_visits'][-7:]) / (sum(g['daily_visits'][:7]) + 1)
        for g in games if g['visits'] >= 25000
    )
    ranks = []
    for g in games:
        if g['visits'] >= 25000 or drift < 0.89:
            continue
        age = g['days_since_release']
        d = [log(x + 1) for x in g['daily_visits'][-age:]]
        if any(b - a >= 1 for a, b in zip(d, d[1:])):
            continue
        h = max(1, len(d) // 2)
        score = (
            mean(d[-3:])
            + 0.2 * (min(g['favorites'] / (g['visits'] + 1) * 100, 7) + 3)
            * (mean(d[-h:]) - mean(d[:h]))
            + 0.3 * log(age + 1)
        )
        if score > 8.6:
            ranks.append((score, g['id']))
    json.dump(
        [g for _, g in sorted(ranks, reverse=True)[:10]],
        open('/output/' + p.stem + '.out', 'w'),
    )
