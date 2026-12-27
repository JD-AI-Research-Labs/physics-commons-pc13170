"""Supplementary finite checks for selector.md and heights.md, standard library only."""
from itertools import product
from math import exp, log


def test_chain(q, a, x):
    """Use H=2 in the score and enumerate all auxiliary choices."""
    stages = [(a, 2)] if a != 2 else [(2, 3), (1, 3)]
    if stages[-1] != (1, 2):
        stages.append((1, 2))
    scores = []
    for path in product(*stages):
        score = 2 * (x == path[0]) + (path[0] == stages[0][1])
        for i in range(len(path) - 1):
            u, v = path[i:i + 2]
            c, = set(stages[i]) & set(stages[i + 1])
            score += 2 * (u == v) - (u == c) - (v == c)
        scores.append((score, path))
    scores.sort(reverse=True)
    best, choices = scores[0]
    assert all(1 <= u <= q for u in choices)
    assert best - scores[1][0] >= 1
    assert choices[-1] == (1 if x == a else 2)


def factor_check(k, q):
    """Compare the two-spin sum for each term in (T2) and the limiting weight."""
    tuples = list(product(range(1, q + 1), repeat=k))
    L = 18
    max_error = 0
    for ix, x in enumerate(tuples):
        weight = 1
        for it, t in enumerate(tuples):
            u = log(it + 1)
            bits = [1 if a == b else 2 for a, b in zip(x, t)]
            total = sum(exp(L * sum((y == b) - (b == 2) for b in bits)
                            + (u - k * L) * (y == 1)) for y in (1, 2))
            assert abs(total - (1 + exp(u - 2 * L * bits.count(2)))) < 1e-10
            weight *= total
        max_error = max(max_error, abs(weight / (ix + 2) - 1))
    return max_error


def check_mandatory(m, h, R=2, L=4):
    """Mandatory edges anchored inside a finite shell, with elementary-square adjacency."""
    def value(x, y, z):
        if max(abs(x), abs(y)) > L:
            return 1 if z >= h else 2
        if max(abs(x), abs(y)) <= R or z >= m + 2 or z <= -3:
            return 0
        if -1 <= z <= m and ((z % 2 == 0 and y > R) or (z % 2 == 1 and y < -R)):
            return 0
        return -1

    def step(p, i):
        return tuple(v + (j == i) for j, v in enumerate(p))

    points = {p: value(*p) for p in product(range(-L-1, L+2), range(-L-1, L+2),
                                           range(-3, m+3))}
    active = {}
    for p, a in points.items():
        for i in range(3):
            b = points.get(step(p, i))
            if b is not None and (min(a, b) == -1 or {a, b} == {1, 2}):
                active[p, i] = set()
    for p in points:
        for i, j in ((0, 1), (0, 2), (1, 2)):
            face = {(p, i), (p, j), (step(p, i), j), (step(p, j), i)}
            if step(step(p, i), j) in points:
                for edge in face:
                    if edge in active:
                        active[edge].update(e for e in face if e in active)
    seen = set()
    stack = [next(iter(active))]
    while stack:
        e = stack.pop()
        if e not in seen:
            seen.add(e)
            stack.extend(active[e] - seen)
    assert len(seen) == len(active)
    for x, y in product(range(-L-1, L+2), repeat=2):
        if max(abs(x), abs(y)) > R:
            assert ((x, y, h-1), 2) in active


if __name__ == "__main__":
    for q in range(3, 8):
        for a, x in product(range(1, q + 1), repeat=2):
            test_chain(q, a, x)
    print("All color tests and unit gaps passed for q=3,...,7")
    print("Maximum relative error at k=5, q=3, L=18:", factor_check(5, 3))
    for m in range(1, 7):
        for h in range(m + 1):
            check_mandatory(m, h)
    print("All 27 mandatory sets connected and all vertical anchors present")
