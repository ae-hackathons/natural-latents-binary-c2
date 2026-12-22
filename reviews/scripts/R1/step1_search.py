"""Step 1b: search for binary laws with T/tau > K, tau by direct minimisation only.

Global sampling (Dirichlet and the draft's (v,z,t) chart incl. log-uniform small v),
then local maximisation of T/tau from the best candidates, then the symmetric
family a=d, b=c and the family b=c.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize, minimize_scalar
from direct_tau import tau_direct, T

K = 1.8183762015524458


def chart(v, z, t):
    return np.array([(1 - v) * (1 + t) / 2, v * (1 + z) / 2, v * (1 - z) / 2, (1 - v) * (1 - t) / 2])


def ratio(p, starts=6, seed=0, k=2):
    p = np.asarray(p, float)
    p = p / p.sum()
    if p[0] * p[3] - p[1] * p[2] == 0:
        return 0.0, 0.0, 0.0
    tau, _ = tau_direct(p, k=k, starts=starts, rng=np.random.default_rng(seed))
    t = T(p)
    if tau < 1e-11:
        return 0.0, tau, t
    return t / tau, tau, t


def job(args):
    seed, n, kind = args
    rng = np.random.default_rng(seed)
    out = []
    for i in range(n):
        if kind == "dir":
            p = rng.dirichlet(np.ones(4) * rng.choice([0.3, 1.0, 3.0]))
        elif kind == "chart":
            p = chart(rng.uniform(0, 0.5), rng.uniform(0, 1), rng.uniform(0, 1))
        else:  # small v, log-uniform, and laws near the boundary
            v = 10 ** rng.uniform(-5, np.log10(0.5))
            p = chart(v, rng.uniform(0, 1) ** 0.3, rng.uniform(0, 1) ** 0.3)
        r, tau, t = ratio(p, starts=4, seed=seed * 100003 + i)
        out.append((r, tau, t, *p))
    return out


def refine(p, starts=60):
    best = 0
    for k in (2, 3):
        r, tau, t = ratio(p, starts=starts, seed=k, k=k)
        best = max(best, r) if best == 0 else min(best, r)  # smallest ratio = best tau
    return best


def local_max(p0, iters=400):
    # Parametrise the simplex by logits with the last fixed at zero.
    x0 = np.log(np.maximum(p0, 1e-12))
    x0 = x0[:3] - x0[3]

    def law(x):
        e = np.exp(np.append(x, 0.0) - max(0.0, x.max()))
        return e / e.sum()

    def obj(x):
        r, _, _ = ratio(law(x), starts=8, seed=1)
        return -r

    res = minimize(obj, x0, method="Nelder-Mead", options={"maxiter": iters, "xatol": 1e-9, "fatol": 1e-13})
    p = law(res.x)
    return -res.fun, p


if __name__ == "__main__":
    tasks = []
    for s in range(48):
        tasks.append((1000 + s, 2500, "dir"))
        tasks.append((2000 + s, 2500, "chart"))
        tasks.append((3000 + s, 1500, "small"))
    with Pool(16) as pool:
        res = [row for chunk in pool.map(job, tasks) for row in chunk]
    res = np.array(res)
    print("laws sampled:", len(res))
    order = np.argsort(-res[:, 0])
    print("top 10 sampled ratios (screening, 4 starts, k=2):")
    for i in order[:10]:
        print("  %.10f  tau=%.6f  p=%s" % (res[i, 0], res[i, 1], np.array2string(res[i, 3:], precision=6)))
    print("sampled laws with screening ratio > K:", int((res[:, 0] > K).sum()))
    # Re-check any screening violators with many starts and k = 2, 3.
    for i in order[:20]:
        if res[i, 0] > K - 1e-3:
            print("  refine", res[i, 3:], "->", refine(res[i, 3:]))

    # Local maximisation from distinct top candidates (canonicalised by symmetry).
    def canon(p):
        a, b, c, d = p
        if a * d < b * c:
            a, b, c, d = b, a, d, c
        if a < d:
            a, d = d, a
        if b < c:
            b, c = c, b
        return np.array([a, b, c, d])

    seeds, seen = [], []
    for i in order:
        q = canon(res[i, 3:])
        if all(np.abs(q - s).max() > 0.02 for s in seen):
            seen.append(q)
            seeds.append(q)
        if len(seeds) == 24:
            break
    # Add the draft's p* neighbourhood-free starts: symmetric Seinari point and random mixed-regime laws.
    seeds += [chart(0.11, 0.0, 0.0), chart(0.05, 0.5, 0.3), chart(0.2, 0.2, 0.1), chart(0.01, 0.0, 0.5)]
    with Pool(16) as pool:
        lm = pool.map(local_max, seeds)
    lm.sort(key=lambda t: -t[0])
    print("local maxima of T/tau (Nelder-Mead from 28 starts):")
    for r, p in lm[:12]:
        print("  %.12f  p=%s" % (r, np.array2string(canon(p), precision=9)))
    rbest, pbest = lm[0]
    print("best local max refined (60 starts, k=2,3):", "%.12f" % refine(pbest, starts=60), canon(pbest))

    # Symmetric family a=d, b=c.
    f = lambda v: -ratio(chart(v, 0, 0), starts=10)[0]
    vs = np.linspace(0.02, 0.3, 281)
    rs = [-f(v) for v in vs]
    v0 = vs[int(np.argmax(rs))]
    r = minimize_scalar(f, bracket=(v0 - 0.002, v0, v0 + 0.002), tol=1e-10)
    print("symmetric family a=d,b=c: max ratio %.9f at v=%.9f" % (-r.fun, r.x))

    # b=c family, two parameters (v, t).
    g = lambda x: -ratio(chart(x[0], 0, x[1]), starts=10)[0]
    r2 = minimize(g, [0.11, 0.05], method="Nelder-Mead", options={"xatol": 1e-11, "fatol": 1e-14, "maxiter": 2000})
    print("b=c family: max ratio %.12f at v=%.10f t=%.10f  p=%s" % (-r2.fun, r2.x[0], r2.x[1], chart(r2.x[0], 0, r2.x[1])))
    print("draft: K in (1.8183762015524, 1.8183762015525), v*=0.1098078098, x*=0.0247172989 (t*=2x/(1-v)=%.10f)" % (2 * 0.02471729886845 / (1 - 0.10980780979351)))
