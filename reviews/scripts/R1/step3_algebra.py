"""Step 3: symbolic and high-precision checks of the analytic steps (sections 2, 3, 4, 6).

Everything is recomputed from definitions with sympy/mpmath; nothing is imported
from the draft's verifier.
"""

import sympy as sp
import mpmath as mp

mp.mp.dps = 40
ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


a, b, c, d, t, j, k, s, v, x, y, u, r, lam = sp.symbols("a b c d t j k s v x y u r lambda", positive=True)
e = lambda q: -q * sp.log(q)
h = lambda q: e(q) + e(1 - q)
F = lambda q, i: e(q) + e(i) - e(q + i)


def num(expr, subs):
    return sp.N(expr.subs(subs), 30)


pt = {a: sp.Rational(47, 100), b: sp.Rational(6, 100), c: sp.Rational(4, 100), d: sp.Rational(43, 100)}
pt2 = {a: sp.Rational(61, 100), b: sp.Rational(17, 100), c: sp.Rational(3, 100), d: sp.Rational(19, 100)}

# ---------- Section 2 ----------
J = e(a) + e(b) + e(c) + e(d)
R = h(a + b) + h(a + c)
I = R - J
W = 2 * J - R
B = lambda q: F(q, b) + F(q, c)
# Singleton 11: direct D(g) with g = [cell is 11].
HgU = F(c, d)  # given U=1 (mass c+d), g=1 w.p. d/(c+d)
HgV = F(b, d)
S_direct = I + 2 * HgU + 2 * HgV - h(d)
S_draft1 = I + 2 * B(d) - h(d)
S_draft2 = B(d) + e(a + b) + e(a + c) - e(a) - e(1 - d)
for P in (pt, pt2):
    check("S forms agree", abs(num(S_direct - S_draft1, P)) < 1e-25 and abs(num(S_direct - S_draft2, P.copy() | {})) < 1e-25)
# W = B(d) + B(a)
for P in (pt, pt2):
    check("W = B(a)+B(d)", abs(num(W - B(d) - B(a), P)) < 1e-25)

# Contact coefficients: (A+j)(D+j) = g + j with g = u^2 - w, AD = u^2, A + D = s = 1 - b - c.
A_, D_ = sp.symbols("A D", positive=True)
expr = (A_ + j) * (D_ + j) - (A_ * D_ - b * c + j)
expr = expr.subs({D_: 1 - b - c - A_})
for jj in (b, c):
    check("(A+j)(D+j) = g + j", sp.simplify(expr.subs(j, jj)) == 0)
# g = u^2/(s+u) on the cubic.
f = u**2 * (u - v) - b * c * (u + 1 - v)
gexpr = sp.simplify((u**2 - b * c) - u**2 / (1 - v + u))
check("g = u^2-w = u^2/(s+u) on the cubic", sp.simplify(gexpr * (1 - v + u) - f) == 0)

# Numerical contact at a reference table: tangent coefficients vs Lemma 3.1 closed forms.
def contact(bv, cv):
    vv, ww = bv + cv, bv * cv
    uu = mp.findroot(lambda q: q**2 * (q - vv) - ww * (q + 1 - vv), vv ** (mp.mpf(2) / 3) + vv)
    ss = 1 - vv
    rho = mp.sqrt(ss**2 - 4 * uu**2)
    return uu, (ss + rho) / 2, (ss - rho) / 2


bv, cv = mp.mpf("0.06"), mp.mpf("0.04")
uu, AA, DD = contact(bv, cv)
q = [AA, bv, cv, DD]
mu = [AA + bv, cv + DD]
nu = [AA + cv, bv + DD]
cells = [(0, 0), (0, 1), (1, 0), (1, 1)]
coef = [-3 * mp.log(q[i]) + 2 * mp.log(mu[x_]) + 2 * mp.log(nu[y_]) for i, (x_, y_) in enumerate(cells)]
ss = 1 - bv - cv
gg = uu**2 / (ss + uu)
L0 = mp.log((ss + 2 * uu) / (ss + uu) ** 2)
Lb = 2 * mp.log(gg + bv) - 3 * mp.log(bv)
Lc = 2 * mp.log(gg + cv) - 3 * mp.log(cv)
check("tangent coefficients = (L0, Lb, Lc, L0)", max(abs(coef[0] - L0), abs(coef[3] - L0), abs(coef[1] - Lb), abs(coef[2] - Lc)) < 1e-30)

# ---------- Section 3: face derivatives ----------
m = (1 - v) / 2
bb = v / 2
aa, dd = m + x, m - x
Jy0 = e(aa) + 2 * e(bb) + e(dd)
Ry0 = 2 * h(aa + bb)
Iy0 = Ry0 - Jy0
Cy0 = (2 * Jy0 - Ry0) / 2
Sy0 = Iy0 + 4 * F(dd, bb) - h(dd)
dIC = sp.diff(Iy0 - Cy0, x)
dSI = sp.diff(Sy0 - Iy0, v)
claimed_IC = 3 * sp.log((1 - 2 * x) / (1 + 2 * x)) - 2 * sp.log(dd / aa)
claimed_SI = 2 * sp.log(2 * dd / v) + sp.log((1 - dd) / dd) / 2
P0 = {v: sp.Rational(11, 100), x: sp.Rational(25, 1000)}
check("(I-C)_x formula", abs(num(dIC - claimed_IC, P0)) < 1e-25)
check("(S-I)_v formula", abs(num(dSI - claimed_SI, P0)) < 1e-25)

# ---------- Section 6: chord lemma ----------
# Along the chord a + d = s fixed, b, c fixed; tau = W - Phi(q) with Phi(q) constant.
kk = sp.Symbol("k", positive=True)
dch = s - a
Jc = e(a) + e(b) + e(c) + e(dch)
Rc = h(a + b) + h(a + c)
M0 = (2 * kk + 1) * Jc - (kk + 1) * Rc  # + const
lamv = a * dch
claimed = -(2 * kk + 1) * s + (kk + 1) * sum((s + 2 * jj) * lamv / (lamv + jj * (s + jj)) for jj in (b, c))
diffexpr = lamv * sp.diff(M0, a, 2) - claimed
Pc = {a: sp.Rational(55, 100), b: sp.Rational(5, 100), c: sp.Rational(3, 100), s: sp.Rational(92, 100), kk: sp.Rational(9, 5)}
Pc2 = {a: sp.Rational(81, 100), b: sp.Rational(1, 100), c: sp.Rational(7, 1000), s: sp.Rational(983, 1000), kk: sp.Rational(11, 5)}
check("chord lemma: lambda*M0'' formula", abs(num(diffexpr, Pc)) < 1e-25 and abs(num(diffexpr, Pc2)) < 1e-25)
# M1 = k tau - S, S = B(d) + e(a+b) + e(a+c) - e(a) - e(1-d)
Sc = F(dch, b) + F(dch, c) + e(a + b) + e(a + c) - e(a) - e(1 - dch)
M1 = kk * (2 * Jc - Rc) - Sc
claimed1 = (
    -(2 * kk + 1) / a
    + (kk + 1) * sum(1 / (a + jj) for jj in (b, c))
    - 1 / (a + b + c)
    + (kk - 1) * (sum(1 / (dch + jj) for jj in (b, c)) - 2 / dch)
)
d1 = sp.diff(M1, a, 2) - claimed1
check("chord lemma: M1'' formula", abs(num(d1, Pc)) < 1e-25 and abs(num(d1, Pc2)) < 1e-25)
# Symmetry M0'(m) = 0
check("M0'(m) = 0", abs(num(sp.diff(M0, a).subs(a, s / 2), Pc)) < 1e-25)

# Large tail: v^2 M0'' bound algebra.
z = sp.Symbol("z", nonnegative=True)
bound = -(kk + 1) * v / (1 - v) + 2 * (kk + 1) * v**2 / (1 - v**2)
check("-(k+1)v/s + 2(k+1)v^2/(1-v^2) = -(k+1)v/(1+v)", sp.simplify(bound + (kk + 1) * v / (1 + v)) == 0)
Jray = 2 * e((1 - v) / 2) + e(v * (1 + z) / 2) + e(v * (1 - z) / 2)
Rray = 2 * h((1 + v * z) / 2)
check("J'' = -1/(vs) on the ray", sp.simplify(sp.diff(Jray, v, 2) + 1 / (v * (1 - v))) == 0)
Rpp = sp.simplify(sp.diff(Rray, v, 2))
check("R'' = -2z^2/(1-v^2z^2)", sp.simplify(Rpp + 2 * z**2 / (1 - v**2 * z**2)) == 0)
# v_c from f(m) = 0 at the centre.
vv = sp.Symbol("vv", positive=True)
fm = ((1 - vv) / 2) ** 2 * ((1 - vv) / 2 - vv) - vv**2 * (1 - z**2) / 4 * ((1 - vv) / 2 + 1 - vv)
vc = 1 / (2 + sp.sqrt(4 - 3 * z**2))
check("f(m) = 0 at v_c (z = 0.3, 0.9)", all(abs(sp.N(fm.subs({z: zz, vv: vc.subs(z, zz)}))) < 1e-25 for zz in (sp.Rational(3, 10), sp.Rational(9, 10))))

# ---------- Section 6, small disagreement: each numeric step ----------
print("-- small-v constants --")
vmax = mp.mpf("0.01")
check("0.8 v^(2/3) < 0.04 at v=.01", 0.8 * vmax ** (mp.mpf(2) / 3) < 0.04)
check("v^(1/3) < 0.22 at v=.01", vmax ** (mp.mpf(1) / 3) < 0.22)
check("0.512-0.64*0.22-1.04/4 > 0", mp.mpf("0.512") - mp.mpf("0.64") * mp.mpf("0.22") - mp.mpf("1.04") / 4 > 0)
check("0.04^2/0.495 < 0.0033", mp.mpf("0.0016") / mp.mpf("0.495") < mp.mpf("0.0033"))
check("0.99 - 0.0033 > 0.985", mp.mpf("0.99") - mp.mpf("0.0033") > mp.mpf("0.985"))
check("0.64 v^(4/3)/0.985 < 0.15 v at v<=.01", 0.64 * vmax ** (mp.mpf(1) / 3) / mp.mpf("0.985") < 0.15)
check("-log(0.0015) > 6.5", -mp.log("0.0015") > 6.5)
check("1-D-logA-2v/A-4 > -3.023 (worst case D=.0015, A->1, v=.01, A=.985)", 1 - mp.mpf("0.0015") - 0 - 2 * mp.mpf("0.01") / mp.mpf("0.985") - 4 > -3.023)
check("v/a < 0.011 with a>0.98", mp.mpf("0.01") / mp.mpf("0.98") < 0.011)
check("0.04/0.98 < 0.041", mp.mpf("0.04") / mp.mpf("0.98") < 0.041)
check("U(1) = 3log3-4log2 > 0.5", 3 * mp.log(3) - 4 * mp.log(2) > 0.5)
check("6.5 + log(0.985) + 0.5 > 6.98", 6.5 + mp.log("0.985") + 0.5 > 6.98)
check("2*0.01/0.985 < 0.021", 2 * mp.mpf("0.01") / mp.mpf("0.985") < 0.021)
check("M1(2D)/D: 0.8*6.98 - 1.8*3.034 - 0.041 > 0", mp.mpf("0.8") * mp.mpf("6.98") - mp.mpf("1.8") * mp.mpf("3.034") - mp.mpf("0.041") > 0)
# I(2D) > 5D : 2(1-2D-log 2D) - (L + 0.021 + 4 - 4log2) with L = -log D >= 6.5
Iexpr = lambda Lv, Dv: 2 * (1 - 2 * Dv + Lv - mp.log(2)) - (Lv + 0.021 + 4 - 4 * mp.log(2))
check("I(2D)/D > 5 (L>=6.5, D<=.0015)", Iexpr(mp.mpf(6.5), mp.mpf("0.0015")) > 5)
check("3(2log2-1) value", abs(3 * (2 * mp.log(2) - 1) - mp.mpf("1.1588830833596715")) < 1e-15)
check("M0(2D)/D: 0.8*5 - 1.8*3(2log2-1) > 0", mp.mpf("0.8") * 5 - mp.mpf("1.8") * 3 * (2 * mp.log(2) - 1) > 0)
check("log(1 + 0.495/0.01) > 3", mp.log(1 + mp.mpf("0.495") / mp.mpf("0.01")) > 3)
check("0.04/0.495 < 0.081", mp.mpf("0.04") / mp.mpf("0.495") < 0.081)
check("M1(m)/v: 0.8*3 - 1.8*0.7 - 0.15*(1.8*3.023+0.081) > 0", mp.mpf("2.4") - mp.mpf("1.26") - mp.mpf("0.15") * (mp.mpf("1.8") * mp.mpf("3.023") + mp.mpf("0.081")) > 0)
check("log 2 < 0.7", mp.log(2) < 0.7)
# U'(r) = log(1+2/r) - 2/(1+r) > 0 on a fine log grid, and its asymptotics.
worst = min(mp.log(1 + 2 / rr) - 2 / (1 + rr) for rr in [mp.mpf(10) ** (q / 50) for q in range(-400, 401)])
check("U'(r) > 0 on r in [1e-8, 1e8] (min %s)" % mp.nstr(worst, 5), worst > 0)
rr = sp.Symbol("rr", positive=True)
Up = sp.log(1 + 2 / rr) - 2 / (1 + rr)
# Analytic: d/dr [ (1+r) log(1+2/r) ] ... use derivative of phi(r) = log(1+2/r) - 2/(1+r); phi -> 0 at infinity and phi' < 0.
phip = sp.simplify(sp.diff(Up, rr))
check("phi'(r) < 0 symbolic (phi = log(1+2/r) - 2/(1+r))", sp.simplify(phip - (-2 / (rr * (rr + 2)) + 2 / (1 + rr) ** 2)) == 0)
# -2/(r(r+2)) + 2/(1+r)^2 = 2[(r(r+2)) - (1+r)^2] / (r(r+2)(1+r)^2) = -2/(r(r+2)(1+r)^2) < 0, so phi decreases to 0, phi > 0.
check("r(r+2) - (1+r)^2 = -1", sp.expand(rr * (rr + 2) - (1 + rr) ** 2) == -1)

# h(t) >= t(1 - t - log t)
worst = min(h(sp.Float(tv, 30)) - tv * (1 - tv - sp.log(tv)) for tv in [sp.Rational(1, 10**q) for q in range(1, 12)])
check("h(t) >= t(1-t-log t) at sample t", worst >= 0)

print("ALL PASS" if ok else "SOME FAIL")
