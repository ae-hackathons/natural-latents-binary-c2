"""Step 4: randomised containment test of grid.py's interval operations against mpmath.

For each operation, the exact result for the exact endpoints (computed at 80 digits)
must lie inside the returned interval. Also reports the width of log enclosures.
"""

import os, sys, random
from fractions import Fraction
from pathlib import Path
import mpmath as mp

here = Path(__file__).resolve().parent
draft = Path(os.environ.get("DRAFT_DIR", here.parent.parent.parent / "experiments" / "E002-price"))
sys.path.insert(0, str(draft))
import grid
from grid import R, S, logint, series

mp.mp.dps = 80
random.seed(2026)


def val(n):
    return mp.mpf(n) / S


def inside(z, x):
    return val(z.lo) <= x <= val(z.hi)


bad = 0
maxw = 0
Fr = lambda n: Fraction(n, S)  # exact value of a grid integer


def inside_exact(z, x):  # x an exact Fraction
    return Fr(z.lo) <= x <= Fr(z.hi)


def inside_log(z, n):  # S*log(n/S) must lie in [z.lo, z.hi]; irrational unless n == S
    x = mp.log(mp.mpf(n) / S) * S
    return z.lo <= x <= z.hi


for _ in range(20000):
    # random positive reals across many scales, rounded outward onto the grid
    a = R(Fraction(random.randint(1, 10**12), 10 ** random.randint(0, 30)))
    b = R(Fraction(random.randint(1, 10**12), 10 ** random.randint(0, 30)))
    A, B = Fr(a.lo), Fr(b.lo)
    L = a.log()
    bad += not inside_log(L, a.lo)
    maxw = max(maxw, (L.hi - L.lo))
    bad += not inside_exact(a * b, A * B)
    bad += not inside_exact(a / b, A / B)
    bad += not inside_exact(a - b, A - B)
    bad += not inside_exact(-a * b, -A * B)
    bad += not inside_exact(a / (-b), -A / B)
    q = a.sqrt()  # sqrt(A) in [q.lo, q.hi]/S  <=>  q.lo^2 <= a.lo*S <= q.hi^2
    bad += not (q.lo * q.lo <= a.lo * S <= q.hi * q.hi)
    # wide intervals: the log enclosure must contain log of both endpoints
    w = R(Fraction(random.randint(1, 10**6), 10**6), Fraction(random.randint(0, 10**5), 10**7))
    if w.lo > 0:
        lw = w.log()
        bad += not (inside_log(lw, w.lo) and inside_log(lw, w.hi))
# series near the extremes of [1,2]
for num, den in [(1, 1), (2, 1), (10**40 + 1, 10**40), (2 * 10**40 - 1, 10**40)]:
    lo, hi = series(num, den)
    x = mp.log(mp.mpf(num) / den) * S
    bad += not (lo <= x <= hi)
print("containment failures:", bad)
print("max log enclosure width (units of 1e-32):", maxw)
print("tail guard 18*S < 8*71*3^71:", 18 * S < 8 * 71 * 3**71, " ratio", mp.nstr(mp.mpf(18) * S / (8 * 71 * mp.mpf(3) ** 71), 5))
