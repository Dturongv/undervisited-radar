import json
from math import log
from pathlib import Path
from statistics import median

for p in Path("/input").glob("*.in"):
    games = json.loads(p.read_text())["games"]
    drift = median(
        sum(g["daily_visits"][-7:]) / (sum(g["daily_visits"][:7]) + 1)
        for g in games if g["visits"] >= 25000
    )
    ranks = []
    for g in games:
        v = g["visits"]
        if v >= 25000 or drift < 0.89:
            continue
        age = g["days_since_release"]
        d = [log(x + 1) for x in g["daily_visits"][-age:]]
        n = len(d)
        if max((b - a for a, b in zip(d, d[1:])), default=0) >= 1:
            continue
        t = (
            6 * sum((2 * i - n + 1) * x for i, x in enumerate(d))
            / max(n ** 3 - n, 1) * min(age, 14) / 14
        )
        f = min(g["favorites"] / (v + 1), 0.07)
        s = min(g["avg_session_min"], 15) / 10
        score = (
            0.64 * sum(d[-3:]) / min(n, 3)
            + 2.42 * t
            + 5.83 * f
            + 0.1 * s
            + 0.22 * log(age + 1)
            + 0.8 * log(drift)
            + 36.91 * (f + s / 30) * t
        )
        if score > 5.89:
            ranks.append((score, g["id"]))
    Path("/output", p.stem + ".out").write_text(
        json.dumps([g for _, g in sorted(ranks, reverse=True)[:10]])
    )
