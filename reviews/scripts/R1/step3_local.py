"""Step 3, section 4: check the derivative formulas by finite differences and sample the
ten inequalities on the local box. Floating point (mpmath); a cross-check, not a proof.
"""

import mpmath as mp
import itertools, random

mp.mp.dps = 50
K = mp.mpf("1.8183762015524458")


def e(t):
    return -t * mp.log(t) if t > 0 else mp.mpf(0)


def h(t):
    return e(t) + e(1 - t)


def root(v, w):
    return mp.findroot(lambda q: q**2 * (q - v) - w * (q + 1 - v), v + v ** (mp.mpf(2) / 3))


def margins(v, X, Y, Kk=K):
    x, y = mp.sqrt(X), mp.sqrt(Y)
    m = (1 - v) / 2
    a, d, b, c = m + x, m - x, (v + y) / 2, (v - y) / 2
    J = e(a) + e(b) + e(c) + e(d)
    R = h(a + b) + h(a + c)
    I, W = R - J, 2 * J - R
    w = b * c
    u = root(v, w)
    assert u < m and a * d > u * u
    s = 1 - v
    g = u * u / (s + u)
    Phi = s * mp.log((s + 2 * u) / (s + u) ** 2) + b * (2 * mp.log(g + b) - 3 * mp.log(b)) + c * (2 * mp.log(g + c) - 3 * mp.log(c))
    tau = W - Phi
    F = lambda p, q: e(p) + e(q) - e(p + q)
    S = I + 2 * (F(d, b) + F(d, c)) - h(d)
    return Kk * tau - I, Kk * tau - W / 2, Kk * tau - S


def formulas(v, X, Y, Kk=K):
    x, y = mp.sqrt(X), mp.sqrt(Y)
    m = (1 - v) / 2
    a, d = m + x, m - x
    w = (v * v - Y) / 4
    u = root(v, w)
    p0 = mp.log(a * d / w) / 2
    q0 = mp.log(u * u / w) / 2
    Arc = lambda t: mp.atanh(mp.sqrt(t)) / mp.sqrt(t) if t > 0 else mp.mpf(1)
    L = lambda t: 2 * Arc(Y / t**2) / t
    Z = mp.mpf(1) / 4 + X - Y / 4
    JX = -Arc(X / m**2) / m
    RX = -Arc(X / Z**2) / Z
    l, r, k = L(v), L(2 * (a * d - w) + v), L(2 * (u * u - w) + v)
    Mv = (2 * Kk + 1) * p0 - 3 * Kk * q0
    Nv = Mv - 2 * p0
    Pv = Mv - mp.log(d * d / w) - mp.log((1 - d) / d) / 2
    MX = (2 * Kk + 1) * JX - (Kk + 1) * RX
    NX = (2 * Kk - 1) * JX - (Kk - mp.mpf(1) / 2) * RX
    PXdiff = 2 * mp.log((d + (v + y) / 2) * (d + (v - y) / 2) / d**2) - mp.log((1 - d) / d)
    PX = MX + PXdiff / (2 * x) if x > 0 else None
    MY = ((Kk - 1) * l + (Kk + 1) * r - 2 * Kk * k) / 4
    NY = ((Kk + 1) * l + (Kk - mp.mpf(1) / 2) * r - 2 * Kk * k) / 4
    PY = MY + (l - L(2 * d + v)) / 2
    return dict(Mv=Mv, Nv=Nv, Pv=Pv, MX=MX, NX=NX, PX=PX, MY=MY, NY=NY, PY=PY, PXdiff=PXdiff)


def fd(v, X, Y):
    eps = mp.mpf("1e-15")
    out = {}
    for name, dv in (("v", (eps, 0, 0)), ("X", (0, eps, 0)), ("Y", (0, 0, eps))):
        p = margins(v + dv[0], X + dv[1], Y + dv[2])
        mn = margins(v - dv[0], X - dv[1], Y - dv[2])
        for lab, i in zip("MNP", range(3)):
            out[lab + name] = (p[i] - mn[i]) / (2 * eps)
    return out


worst = 0
for v, X, Y in [(mp.mpf("0.11"), mp.mpf("0.0006"), mp.mpf("0.0001")), (mp.mpf("0.108"), mp.mpf("0.002"), mp.mpf("0.0003")), (mp.mpf("0.1125"), mp.mpf("0.00002"), mp.mpf("0.00001"))]:
    A, B = formulas(v, X, Y), fd(v, X, Y)
    for key in B:
        rel = abs(A[key] - B[key]) / max(1, abs(B[key]))
        worst = max(worst, rel)
print("max relative error of the 9 derivative formulas vs finite differences:", mp.nstr(worst, 5))

# Sample the inequalities over the box v in [.107,.113], x in [0,.05], y in [0,.02].
random.seed(5)
mins = {}
pts = [(mp.mpf(v), mp.mpf(x), mp.mpf(y)) for v in ("0.107", "0.113") for x in ("0", "0.05") for y in ("0", "0.02")]
pts += [(mp.mpf(random.uniform(0.107, 0.113)), mp.mpf(random.uniform(0, 0.05)), mp.mpf(random.uniform(0, 0.02))) for _ in range(1500)]
for v, x, y in pts:
    f = formulas(v, x * x, y * y)
    tests = {
        "Mv>0": f["Mv"],
        "Nv<0": -f["Nv"],
        "Pv<0": -f["Pv"],
        "MX>0": f["MX"],
        "MX<.37Mv": mp.mpf("0.37") * f["Mv"] - f["MX"],
        "NX<.37Nv": mp.mpf("0.37") * f["Nv"] - f["NX"],
        "PXdiff>0": f["PXdiff"],
        "MY>-2Mv": f["MY"] + 2 * f["Mv"],
        "NY>-2Nv": f["NY"] + 2 * f["Nv"],
        "PY>-2Pv": f["PY"] + 2 * f["Pv"],
    }
    for kname, val in tests.items():
        if kname not in mins or val < mins[kname][0]:
            mins[kname] = (val, (float(v), float(x), float(y)))
print("minimum slack of each local inequality over 1508 sample points (positive = holds):")
for kname, (val, where) in mins.items():
    print("  %-10s %12s at v,x,y=%s" % (kname, mp.nstr(val, 6), where))
