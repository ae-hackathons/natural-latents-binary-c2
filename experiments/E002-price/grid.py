"""Closed intervals on a fixed integer grid. No floating point proof tests."""

from fractions import Fraction
from functools import lru_cache
from math import isqrt

S = 10**32


def ceildiv(n, d):
    return -((-n) // d)


def series(a, b):
    """Enclose S*log(a/b) for 1<=a/b<=2 via 2*atanh((a-b)/(a+b))."""
    assert 0 < b <= a <= 2 * b
    p, q = S * (a - b), a + b
    l, h = p // q, ceildiv(p, q)
    ll, hh = l * l // S, ceildiv(h * h, S)
    lo = hi = 0
    for k in range(1, 71, 2):
        lo += l // k
        hi += ceildiv(h, k)
        l, h = l * ll // S, ceildiv(h * hh, S)
    # 2*sum_{odd k>=71} z^k/k <= 2*3^-71*9/(8*71) < 1/S.
    assert 18 * S < 8 * 71 * 3**71
    return 2 * lo, 2 * hi + 1


LN2 = series(2, 1)


@lru_cache(100000)
def logint(n):
    assert n > 0
    k = n.bit_length() - S.bit_length()
    a, b = n << max(-k, 0), S << max(k, 0)
    if a < b:
        a *= 2
        k -= 1
    lo, hi = series(a, b)
    i, j = k * LN2[0], k * LN2[1]
    return lo + min(i, j), hi + max(i, j)


def raw(lo, hi):
    assert isinstance(lo, int) and isinstance(hi, int) and lo <= hi
    z = object.__new__(R)
    z.lo, z.hi = lo, hi
    return z


def box(t):
    if isinstance(t, R):
        return t
    if isinstance(t, int):
        return raw(t * S, t * S)
    q = Fraction(t) * S
    return raw(q.numerator // q.denominator, ceildiv(q.numerator, q.denominator))


class R:
    __slots__ = ("lo", "hi")

    def __new__(cls, t, r=0):
        a, b = box(t), box(r)
        delta = max(abs(b.lo), abs(b.hi))
        return raw(a.lo - delta, a.hi + delta)

    def __repr__(self):
        def fmt(n):
            q, r = divmod(abs(n), S)
            return ("-" if n < 0 else "") + str(q) + "." + str(r).zfill(32)

        return "[" + fmt(self.lo) + ", " + fmt(self.hi) + "]"

    def __float__(self):
        return (self.lo + self.hi) / (2 * S)

    def lower(self):
        return raw(self.lo, self.lo)

    def upper(self):
        return raw(self.hi, self.hi)

    def mid(self):
        m = (self.lo + self.hi) // 2
        return raw(m, m)

    def union(self, o):
        return raw(min(self.lo, o.lo), max(self.hi, o.hi))

    def is_zero(self):
        return self.lo == self.hi == 0

    def __lt__(self, o):
        return self.hi < box(o).lo

    def __gt__(self, o):
        return self.lo > box(o).hi

    def __le__(self, o):
        return self.hi <= box(o).lo

    def __ge__(self, o):
        return self.lo >= box(o).hi

    def __abs__(self):
        a, b = abs(self.lo), abs(self.hi)
        return raw(0 if self.lo <= 0 <= self.hi else min(a, b), max(a, b))

    def __neg__(self):
        return raw(-self.hi, -self.lo)

    def __add__(self, o):
        b = box(o)
        return raw(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __sub__(self, o):
        return self + (-box(o))

    def __rsub__(self, o):
        return box(o) + (-self)

    def __mul__(self, o):
        b = box(o)
        a = (self.lo * b.lo, self.lo * b.hi, self.hi * b.lo, self.hi * b.hi)
        return raw(min(a) // S, ceildiv(max(a), S))

    __rmul__ = __mul__

    def __truediv__(self, o):
        b = box(o)
        assert b.lo > 0 or b.hi < 0
        a = [(i * S, j) for i in (self.lo, self.hi) for j in (b.lo, b.hi)]
        return raw(min(n // d for n, d in a), max(ceildiv(n, d) for n, d in a))

    def __rtruediv__(self, o):
        return box(o) / self

    def __pow__(self, k):
        assert type(k) == int and k >= 0
        a = box(1)
        for _ in range(k):
            a = a * self
        return a

    def log(self):
        return raw(logint(self.lo)[0], logint(self.hi)[1])

    def sqrt(self):
        l, h = isqrt(self.lo * S), isqrt(self.hi * S)
        return raw(l, h + (h * h < self.hi * S))
