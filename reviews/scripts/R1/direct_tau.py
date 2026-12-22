"""Direct numerical tau and T for binary laws, from the definition only.

D(L) = I(U;V|L) + I(L;U|V) + I(L;V|U)
     = 2H(UL) + 2H(VL) + 2H(UV) - 3H(UVL) - H(L) - H(U) - H(V)   (nats).
The latent is a stochastic kernel P(l | u,v) on k labels, parametrised by
softmax logits. No cubic, no contact formula, no score decomposition.
"""

import itertools
import numpy as np
from scipy.optimize import minimize

UIDX = np.array([0, 0, 1, 1])  # cell order (00, 01, 10, 11)
VIDX = np.array([0, 1, 0, 1])


def xlogx(t):
    t = np.asarray(t, float)
    out = np.zeros_like(t)
    m = t > 0
    out[m] = t[m] * np.log(t[m])
    return out


def H(m):
    return -xlogx(m).sum()


def D_joint(n):
    """n: 4 x k array of joint masses P(cell, l). Direct entropy expansion."""
    nUL = np.stack([n[UIDX == 0].sum(0), n[UIDX == 1].sum(0)])
    nVL = np.stack([n[VIDX == 0].sum(0), n[VIDX == 1].sum(0)])
    p = n.sum(1)
    nL = n.sum(0)
    mu = np.array([p[UIDX == 0].sum(), p[UIDX == 1].sum()])
    nu = np.array([p[VIDX == 0].sum(), p[VIDX == 1].sum()])
    return 2 * H(nUL) + 2 * H(nVL) + 2 * H(p) - 3 * H(n) - H(nL) - H(mu) - H(nu)


def D_cmi(n):
    """Same score as a literal sum of three conditional mutual informations."""
    k = n.shape[1]
    P = np.zeros((2, 2, k))
    for z in range(4):
        P[UIDX[z], VIDX[z]] = n[z]

    def cmi(P, axes):  # I(A;B|C) for axes order (A,B,C)
        Q = np.transpose(P, axes)
        pc = Q.sum((0, 1))
        pac = Q.sum(1)
        pbc = Q.sum(0)
        tot = 0.0
        for a in range(Q.shape[0]):
            for b in range(Q.shape[1]):
                for c in range(Q.shape[2]):
                    if Q[a, b, c] > 0:
                        tot += Q[a, b, c] * np.log(Q[a, b, c] * pc[c] / (pac[a, c] * pbc[b, c]))
        return tot

    return cmi(P, (0, 1, 2)) + cmi(P, (2, 0, 1)) + cmi(P, (2, 1, 0))


def grad_joint(n):
    """dD/dn_{z,l}; the '-1' terms cancel since 2+2+2-3-1-1-1 = 0."""
    nUL = np.stack([n[UIDX == 0].sum(0), n[UIDX == 1].sum(0)])
    nVL = np.stack([n[VIDX == 0].sum(0), n[VIDX == 1].sum(0)])
    p = n.sum(1)
    nL = n.sum(0)
    mu = np.array([p[UIDX == 0].sum(), p[UIDX == 1].sum()])
    nu = np.array([p[VIDX == 0].sum(), p[VIDX == 1].sum()])
    lg = lambda t: np.log(np.maximum(t, 1e-300))
    g = (
        -2 * lg(nUL[UIDX])
        - 2 * lg(nVL[VIDX])
        - 2 * lg(p)[:, None]
        + 3 * lg(n)
        + lg(nL)[None, :]
        + lg(mu[UIDX])[:, None]
        + lg(nu[VIDX])[:, None]
    )
    return g


def tau_direct(p, k=2, starts=20, rng=None, x0s=None, tol=1e-13):
    p = np.asarray(p, float)
    rng = np.random.default_rng(0) if rng is None else rng

    def f(theta):
        th = theta.reshape(4, k)
        th = th - th.max(1, keepdims=True)
        s = np.exp(th)
        s /= s.sum(1, keepdims=True)
        n = p[:, None] * s
        val = D_joint(n)
        g = grad_joint(n)
        gt = n * (g - (s * g).sum(1, keepdims=True))
        return val, gt.ravel()

    best = (np.inf, None)
    inits = list(x0s or [])
    for _ in range(starts):
        inits.append(rng.normal(scale=rng.choice([0.5, 2.0, 5.0]), size=4 * k))
    for x0 in inits:
        r = minimize(f, x0, jac=True, method="L-BFGS-B", options={"maxiter": 3000, "ftol": tol, "gtol": 1e-11})
        if r.fun < best[0]:
            best = (r.fun, r.x)
    return best


def partitions():
    def rec(g):
        if len(g) == 4:
            yield tuple(g)
        else:
            for j in range(max(g) + 2):
                yield from rec(g + [j])

    return list(rec([0]))


def code_score(p, g):
    k = max(g) + 1
    n = np.zeros((4, k))
    for z in range(4):
        n[z, g[z]] = p[z]
    return D_joint(n)


def T_all(p):
    return {g: code_score(p, g) for g in partitions()}


def T(p):
    return min(T_all(p).values())
