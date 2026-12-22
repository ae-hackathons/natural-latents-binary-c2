"""Heuristics to locate contact switches. No part of the proof."""

from math import log
from scipy.optimize import brentq, root, differential_evolution


def e(t):
    return -t * log(t) if t > 0 else 0


def h(t):
    return e(t) + e(1 - t)


def vals(v, x, y=0):
    b, c = (v + y) / 2, (v - y) / 2
    m = (1 - v) / 2
    a, d = m + x, m - x
    u = brentq(lambda u: u * u * (u - v) - b * c * (u + 1 - v), v, 1)
    z = max(m * m - u * u, 0) ** 0.5
    j = e(a) + e(d) + e(b) + e(c)
    r = h(a + b) + h(a + c)
    i = r - j
    f = lambda a, b: e(a) + e(b) - e(a + b)
    s = i + 2 * (f(d, b) + f(d, c)) - h(d)
    tau = (
        2 * j
        - r
        - (3 * (e(m - z) + e(m + z) + e(b) + e(c)) - 2 * (h(m + z + b) + h(m + z + c)))
        if x < z
        else i
    )
    return (i, j - max(h(a + b), h(a + c)), s, tau)


def triple(vx):
    i, j, s, t = vals(*vx)
    return [i - j, i - s]


def ratio(p):
    i, j, s, t = vals(*p)
    return min(i, j, s) / t if t > 1e-9 else 0


if __name__ == "__main__":
    ans = root(triple, [0.11, 0.024]).x
    print(ans, vals(*ans), ratio(ans))
    for x in (
        0,
        0.01,
        0.02,
        *ans[1:],
        0.03,
        0.04,
        0.07,
        0.10,
        0.15,
        0.2,
        0.25,
        0.3,
        0.35,
        0.39,
        0.42,
        0.45,
        0.47,
    ):
        v = brentq(
            lambda v: triple((v, x))[0], 0.0000001, min(0.23, 0.99 * (1 - 2 * x))
        )
        print(x, v, vals(v, x), ratio((v, x)))
    for y in [0, 0.002, 0.02, 0.04, 0.055, 0.075, 0.09, 0.10, 0.11, 0.12, 0.13, 0.15]:
        opt = differential_evolution(
            lambda p: -ratio((*p, y)),
            [(max(y, 0.0001), 0.28), (0, 0.355)],
            tol=1e-10,
            seed=12,
        )
        print(y, opt.x, -opt.fun)
