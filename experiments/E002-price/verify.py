"""Proof checks for the binary ratio. Standard library by default, --arb for python-flint.
All proof comparisons use real balls. Floats propose root brackets and cuts only.
"""

import sys

if "--arb" in sys.argv:
    from flint import arb as R, ctx

    ctx.prec = 128
else:
    from grid import R
from functools import lru_cache
from itertools import product
from collections import Counter

if not __debug__:
    raise RuntimeError("assertions must be enabled")


def dec(s):
    return R(str(s))


def E(x):
    return -x * x.log() if not x.is_zero() else R(0)


def h(x):
    return E(x) + E(1 - x)


def F(x, y):
    return E(x) + E(y) - E(x + y)


def cubic(v, w):
    """Return interval for u satisfying u²(u-v)=w(u+1-v)."""
    a, b = float(v.mid()), float(w.mid())
    l, r = a, 1.0
    for _ in range(56):
        t = (l + r) / 2
        if t * t * (t - a) < b * (t + 1 - a):
            l = t
        else:
            r = t
    # Validate both endpoints, including rounded input.
    f = lambda u: u * u * (u - v) - w * (u + 1 - v)
    t = R(t)
    # One Newton proposal. No accuracy assumption on the proposal.
    n = t - f(t) / (3 * t * t - 2 * t * v - w)
    q = R(n.mid(), "1e-19")
    assert f(q.lower()) < 0 < f(q.upper()) and q > 0
    return q


def potential(v, y):
    w = (v * v - y * y) / 4
    u = cubic(v, w)
    s = 1 - v
    assert u < s / 2 and u > v
    g = u * u / (s + u)
    b, c = (v + y) / 2, (v - y) / 2
    return (
        ((s + 2 * u) / (s + u) ** 2).log(),
        2 * (g + b).log() - 3 * b.log(),
        2 * (g + c).log() - 3 * c.log(),
        u,
    )


def law(v, z, t):
    return (
        (1 - v) * (1 + t) / 2,
        v * (1 + z) / 2,
        v * (1 - z) / 2,
        (1 - v) * (1 - t) / 2,
    )


def scores(v, x):
    a, b, c, d = (1 - v) / 2 + x, v / 2, v / 2, (1 - v) / 2 - x
    J = E(a) + E(b) * 2 + E(d)
    H = h(a + b)
    I = 2 * H - J
    return I, J - H, I + 4 * F(d, b) - h(d)


def tie(v, x):
    i, r, s = scores(v, x)
    return i - r, s - i


def peak():
    # Face signs for the equations I-C=0 and S-I=0 (Poincare-Miranda)
    x = R("0.02471729886845020080556373", "4e-20")
    v = R("0.10980780979351126267732400", "1e-21")
    # Mean value in the free coordinate of each face.
    for t, sign in [(v.lower(), 1), (v.upper(), -1)]:
        a, d = (1 - t) / 2 + x, (1 - t) / 2 - x
        fx = 3 * ((1 - 2 * x) / (1 + 2 * x)).log() - 2 * (d / a).log()
        assert sign * (tie(t, x.mid())[0] + fx * (x - x.mid())) > 0
    for t, sign in [(x.lower(), 1), (x.upper(), -1)]:
        d = (1 - v) / 2 - t
        gv = 2 * (2 * d / v).log() + ((1 - d) / d).log() / 2
        assert sign * (tie(v.mid(), t)[1] + gv * (v - v.mid())) > 0
    a, b, c, d = (1 - v) / 2 + x, v / 2, v / 2, (1 - v) / 2 - x
    A, B, C, u = potential(v, R(0))
    assert a * d > u * u
    i, r, s = scores(v, x)
    tau = 2 * r - (1 - v) * A - b * B - c * C
    assert tau > 0
    K = i / tau
    assert dec("1.8183762015524") < K < dec("1.8183762015525")
    print("peak", v, x, "ratio", K)

    # Exhaust all partitions as restricted growth strings.
    def partitions(g):
        if len(g) == 4:
            yield g
        else:
            for j in range(int(max(g)) + 2):
                yield from partitions(g + str(j))

    def H(*codes):
        cells = {}
        for key, p in zip(zip(*codes), (a, b, c, d)):
            cells[key] = cells.get(key, 0) + p
        return sum(E(p) for p in cells.values())

    codes = list(partitions("0"))
    assert len(codes) == 15
    for g in codes:
        if g in ("0000", "0001", "0011", "0101"):
            continue
        X, Y = "0011", "0101"
        cost = 2 * H(g, X) + 2 * H(g, Y) - H(g) - H(X) - H(Y) - H(X, Y)
        assert cost > i + dec(".012")
    return K


def rat(a, b):
    return R(a) / b


def span(a, b):
    return R(a).union(R(b))


def arc(t):
    # atanh(sqrt(t))/sqrt(t), including zero. Positive series.
    assert abs(t) < dec(".1")
    return (
        1
        + t / 3
        + t * t / 5
        + t**3 / 7
        + t**4 / 9
        + R(0, abs(t) ** 5 / (11 * (1 - abs(t))))
    )


def local(K, v, x, y):
    X, Y = x * x, y * y
    m = (1 - v) / 2
    a, d = m + x, m - x
    w = (v * v - Y) / 4
    # Monotonicity in v and w (regarded as separate arguments).
    u = span(cubic(v.lower(), w.lower()), cubic(v.upper(), w.upper()))
    assert w > 0 and u < m and u > v and d > 0 and v > y and m * m - X > u * u
    P = ((m * m - X) / w).log() / 2
    Q = (u * u / w).log() / 2
    T = rat(1, 4) + X - Y / 4
    jx = -arc(X / (m * m)) / m
    rx = -arc(X / (T * T)) / T

    def L(t):
        return 2 * arc(Y / (t * t)) / t

    J = L(v)
    H = L(2 * (m * m - X - w) + v)
    G = L(2 * (u * u - w) + v)
    Mv = (2 * K + 1) * P - 3 * K * Q
    Cv = Mv - 2 * P
    Sv = Mv - (d * d / w).log() - ((1 - d) / d).log() / 2
    Mx = (2 * K + 1) * jx - (K + 1) * rx
    Cx = (2 * K - 1) * jx - (K - rat(1, 2)) * rx
    Sdiff = 2 * (((d + v / 2) ** 2 - Y / 4) / (d * d)).log() - ((1 - d) / d).log()
    My = ((K - 1) * J + (K + 1) * H - 2 * K * G) / 4
    Cy = ((K + 1) * J + (K - rat(1, 2)) * H - 2 * K * G) / 4
    Sy = My + (J - L(2 * d + v)) / 2
    # F0/Mv, FC/(-Cv), FS/(-Sv) derivative inequalities.
    return (
        Mv > 0
        and Cv < 0
        and Sv < 0
        and Mx > 0
        and Sdiff > 0
        and Mx < rat(37, 100) * Mv
        and Cx < rat(37, 100) * Cv
        and My > -2 * Mv
        and Cy > -2 * Cv
        and Sy > -2 * Sv
    )


def halves(l, r):
    return (l + r) // 2


def localbox(K, cut=halves):
    # v in [.107,.113], x in [0,.05], y in [0,.02].
    # Check the full Cartesian product by subdivision.
    stats = Counter()

    def check(p):
        v, x, y = p
        if local(K, *[R(lo + hi, hi - lo) / 2000000 for lo, hi in p]):
            stats["local"] += 1
            return
        j = max(range(3), key=lambda i: (p[i][1] - p[i][0]) * (7, 1, 2)[i])
        l, h = p[j]
        assert h - l >= 2, p
        mid = cut(l, h)
        assert l < mid < h
        for t in [(l, mid), (mid, h)]:
            check(p[:j] + [t] + p[j + 1 :])

    check([(107000, 113000), (0, 50000), (0, 20000)])
    print(stats)


# Outside the peak box. Parameters v, z=(b-c)/v and t=(a-d)/(1-v).
@lru_cache(200000)
def corner(vi, zi, ti):
    a, b, c, d = law(R(vi) / UNIT, R(zi) / UNIT, R(ti) / UNIT)
    J = E(a) + E(b) + E(c) + E(d)
    B = F(d, b) + F(d, c)
    W = 2 * J - h(a + b) - h(a + c)
    return a, b, c, d, J, W, B, E(a) + E(1 - d)


@lru_cache(100000)
def plane(vi, zi):
    v, z = R(vi) / UNIT, R(zi) / UNIT
    return potential(v, v * z)


UNIT = 10**9


def tangent(t):
    return -t.log() - 1, t


def ev(line, x):
    return line[0] * x + line[1]


def combo(rows, j):
    # Seek a weight on the constant code. Its construction is heuristic.
    # Verify the selected dyadic weight by interval inequalities.
    l, h = 0.0, 1.0
    for r in rows:
        p, q = float(r[0]), float(r[j])
        if p <= 0 and q <= 0:
            return False
        if q <= 0:
            l = max(l, q / (q - p))
        elif p <= 0:
            h = min(h, q / (q - p))
    if l >= h:
        return False
    w = R((l + h) / 2)
    return w >= 0 and w <= 1 and all(w * r[0] + (1 - w) * r[j] > 0 for r in rows)


def center(p):
    return tuple((a + b) // 2 for a, b in p)


def corners(p, K):
    vi, zi, ti = center(p)
    A, B, C, u = plane(vi, zi)
    a, b, c, d = law(R(vi) / UNIT, R(zi) / UNIT, R(ti) / UNIT)
    L1, L2, L3, L4 = map(tangent, (a + b, a + c, d + c, d + b))
    for i, j, k in product(*p):
        a, b, c, d, J, W, H, G = corner(i, j, k)
        phi = (a + d) * A + b * B + c * C
        m = K * (W - phi)
        s = ev(L1, a + b) + ev(L2, a + c)
        # I = H_X+H_Y-J, S = B+e(a+b)+e(a+c)-e(a)-e(1-d).
        yield (m + J - s - ev(L3, d + c) - ev(L4, d + b), m - H - s + G, m - W / 2)


def certify(K, cut=halves):
    stats = Counter()

    def cover(p):
        (vl, vh), (zl, zh), (tl, th) = p
        if (
            vl >= 107000000
            and vh <= 113000000
            and (UNIT - vl) * th <= 100000000 * UNIT
            and vh * zh <= 20000000 * UNIT
        ):
            stats["peak"] += 1
            return
        rows = list(corners(p, K))
        for j in (0, 1, 2):
            if all(r[j] > 0 for r in rows):
                stats["one"] += 1
                return
        if combo(rows, 1) or combo(rows, 2):
            stats["two"] += 1
            return
        # Dismiss cubes below the contact. u>=v and ad<=max ad.
        v, z, t = R(vl) / UNIT, R(zh) / UNIT, R(tl) / UNIT
        h = (1 - v) ** 2 * (1 - t * t) / 4
        root = h.sqrt()
        if root < v or h * (root - v) < v * v * (1 - z * z) / 4 * (root + 1 - v):
            stats["constant"] += 1
            return
        # Split according to estimated costs, with extra resolution near d=0 and c=0.
        widths = [
            (vh - vl) / (vh / UNIT) ** 0.5,
            (zh - zl) * (vh / (UNIT - zl)) ** 0.5,
            (th - tl) * (UNIT / (UNIT - tl)) ** 0.5,
        ]
        j = max(range(3), key=widths.__getitem__)
        l, r = p[j]
        assert r - l >= 2, p
        mid = cut(l, r)
        assert l < mid < r
        for bounds in ((l, mid), (mid, r)):
            cover(p[:j] + [bounds] + p[j + 1 :])

    def slab(l, h):
        cover([(l * 1000000, h * 1000000), (0, UNIT), (0, UNIT)])
        print("through", h, dict(stats), flush=True)

    for l, h in ((10, 50), (50, 100), (100, 107), (107, 113), (113, 140)):
        slab(l, h)


def seam(cut=halves):
    # At v=.14 and a=d, the constant code suffices for factor 9/5.
    def prove(l, r):
        p = [(140000000, 140000000), (l, r), (0, 0)]
        if all(row[0] > 0 for row in corners(p, rat(9, 5))):
            return 1
        assert r - l >= 2
        m = cut(l, r)
        assert l < m < r
        return prove(l, m) + prove(m, r)

    print("seam intervals", prove(0, UNIT))


def tail():
    # Numerical inequalities for the analytic small-v argument.
    assert -dec(".0015").log() > dec("6.5")
    assert dec(".985").log() > dec("-.02")
    assert 3 * R(3).log() - 4 * R(2).log() > dec(".5")
    assert dec("50.5").log() > 3
    assert dec(".69") < R(2).log() < dec(".70")


if __name__ == "__main__":
    K = peak()
    K0 = dec("1.816")  # multiplier certified away from the local box; must stay below K
    assert K > K0 > rat(9, 5)
    localbox(K)
    tail()
    seam()
    certify(K0)
    print("All certificate checks passed.")
