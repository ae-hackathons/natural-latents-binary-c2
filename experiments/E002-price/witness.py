"""Standalone rational lower witness. Python standard library only.
No contact theorem, interval package, or result from verify.py is used.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("assertions must be enabled")


def series(x):
    # Returns lower and upper bounds for ln(x) on [1,2].
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    s = 2 * sum(z**j / j for j in range(1, 34, 2))
    return s, s + 2 * z**35 / (35 * (1 - z * z))


@lru_cache(None)
def entropy_term(p):
    if not p:
        return Q(0), Q(0)
    assert 0 < p <= 1
    t, k = 1 / p, 0
    while t > 2:
        t, k = t / 2, k + 1
    return tuple(p * (a + k * b) for a, b in zip(series(t), series(Q(2))))


def entropy(P, *variables):
    bins = {}
    for p, labels in zip(P, zip(*variables)):
        bins[labels] = bins.get(labels, 0) + p
    return tuple(map(sum, zip(*(entropy_term(s) for s in bins.values()))))


def score(P, L):
    # For a joint distribution on (U,V,L), expand three conditional MIs.
    U, V = (0, 0, 1, 1) * (len(P) // 4), (0, 1, 0, 1) * (len(P) // 4)
    assert len(P) == len(U) == len(V) == len(L) and min(P) >= 0 and sum(P) == 1
    pos = [entropy(P, U, V), entropy(P, U, L), entropy(P, V, L)]
    neg = [entropy(P, U), entropy(P, V), entropy(P, L)]
    joint = entropy(P, U, V, L)
    return tuple(
        2 * sum(h[i] for h in pos) - sum(h[1 - i] for h in neg) - 3 * joint[1 - i]
        for i in (0, 1)
    )


# The masses are integer multiples of 10^-7.
a, b, d = 4698134, 549039, 4203788
D = 452160
A = a + d - D
mix = Q(a - D, A - D)
mass = 10**7
joint = [mix * p / mass for p in (A, b, b, D)] + [
    (1 - mix) * p / mass for p in (D, b, b, A)
]
p = [Q(t, mass) for t in (a, b, b, d)]
assert all(joint[i] + joint[i + 4] == p[i] for i in range(4))
lower, upper = score(joint, (0, 0, 0, 0, 1, 1, 1, 1))
# Enumerate all 4^4 labeled encoders, including repetitions, independently.
hard = min(score(p, g)[0] for g in product(range(4), repeat=4))
assert lower > 0 and hard > Q(1818376, 1000000) * upper
print("All 256 encoders pass.  T > 1.818376 times this stochastic score.")
print("Deterministic cost at least", hard * 10**12 // 1, "/ 10^12")
print("Stochastic cost at most", -((-upper) * 10**12 // 1), "/ 10^12")
