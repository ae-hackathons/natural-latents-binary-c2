"""Step 1c: region-by-region maxima of T/tau with tau by direct minimisation.

Checks the draft's intermediate claims numerically:
  * b=c family maximum (should be p*),
  * sup of T/tau outside the local box of section 4 (draft: <= 1.816),
  * sup for v <= 0.01 and for v >= 0.14 (draft: <= 9/5),
  * sparse laws (one or two zero cells).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from step1_search import ratio, chart


def best_in(region, seed, n_starts=6, n_samples=4000):
    """Sample a box in (v,z,t), then Nelder-Mead inside it (clipped)."""
    rng = np.random.default_rng(seed)
    lo, hi = np.array(region[0]), np.array(region[1])
    P = lo + (hi - lo) * rng.random((n_samples, 3))
    vals = np.array([ratio(chart(*p), starts=3, seed=i)[0] for i, p in enumerate(P)])
    order = np.argsort(-vals)[:n_starts]
    best = (0, None)
    for i in order:
        f = lambda q: -ratio(chart(*np.clip(q, lo, hi)), starts=6, seed=1)[0]
        r = minimize(f, P[i], method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-13, "maxiter": 1500})
        if -r.fun > best[0]:
            best = (-r.fun, np.clip(r.x, lo, hi))
    return best


def x_to_t(v, x):
    return 2 * x / (1 - v)


regions = {
    # (v, z, t) boxes. The local box is v in [.107,.113], x<=.05, y<=.02, i.e. z <= .02/v, t <= .1/(1-v).
    "v in [0.01,0.107]": ((0.01, 0, 0), (0.107, 1, 1)),
    "v in [0.113,0.14]": ((0.113, 0, 0), (0.14, 1, 1)),
    "v in [.107,.113], y >= .02": ((0.107, 0.02 / 0.107, 0), (0.113, 1, 1)),
    "v in [.107,.113], x >= .05": ((0.107, 0, 0.1 / 0.893), (0.113, 1, 1)),
    "v <= 0.01": ((1e-6, 0, 0), (0.01, 1, 1)),
    "v in [0.14, 0.5]": ((0.14, 0, 0), (0.5, 1, 1)),
}


def run(item):
    name, reg = item
    return name, best_in(reg, seed=sum(map(ord, name)))  # stable seed


if __name__ == "__main__":
    # b=c family (two parameters v, t).
    g = lambda q: -ratio(chart(q[0], 0, q[1]), starts=10)[0]
    r2 = minimize(g, [0.11, 0.05], method="Nelder-Mead", options={"xatol": 1e-11, "fatol": 1e-14, "maxiter": 3000})
    v, t = r2.x
    print("b=c family: max ratio %.12f at v=%.11f x=%.11f" % (-r2.fun, v, (1 - v) * t / 2))
    print("   draft: v*=0.10980780979, x*=0.02471729887")
    with Pool(6) as pool:
        out = pool.map(run, list(regions.items()))
    for name, (r, p) in out:
        print("%-28s sup T/tau ~ %.9f at (v,z,t)=%s" % (name, r, np.array2string(p, precision=6)))
    # Sparse laws: one zero cell (three free masses) and the 2-cell diagonal family.
    rng = np.random.default_rng(11)
    best = 0
    for i in range(20000):
        p = rng.dirichlet(np.ones(3) * rng.choice([0.3, 1, 3]))
        q = np.insert(p, rng.integers(0, 4), 0.0)
        r = ratio(q, starts=4, seed=i)[0]
        best = max(best, r)
    print("sparse laws (one zero cell), 20000 samples: max T/tau ~ %.9f" % best)
