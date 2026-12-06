import json
import math
import pathlib
import statistics

for p in pathlib.Path('/input').glob('*.in'):
    games = json.load(open(p))['games']
    drift = statistics.median(
        sum(g['daily_visits'][-7:]) / (sum(g['daily_visits'][:7]) + 1)
        for g in games if g['visits'] >= 25000
    )
    ranks = []
    for g in games:
        if g['visits'] >= 25000 or drift < 0.89:
            continue
        age = g['days_since_release']
        d = [math.log(x + 1) for x in g['daily_visits'][-age:]]
        if any(b - a >= 1 for a, b in zip(d, d[1:])):
            continue
        t = (
            statistics.linear_regression(range(len(d)), d).slope * min(age, 14) / 14
            if len(d) > 1 else 0
        )
        f = min(g['favorites'] / (g['visits'] + 1), 0.07)
        s = min(g['avg_session_min'], 15)
        score = (
            64 * sum(d[-3:]) / min(len(d), 3)
            + 242 * t
            + 583 * f
            + s
            + 22 * math.log(age + 1)
            + 80 * math.log(drift)
            + 3691 * (f + s / 300) * t
        )
        if score > 589:
            ranks.append((score, g['id']))
    json.dump(
        [g for _, g in sorted(ranks, reverse=True)[:10]],
        open('/output/' + p.stem + '.out', 'w'),
    )
